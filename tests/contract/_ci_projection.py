"""Load a Forge projection with the YAML subset its renderer emits.

The CI projections are rendered by ETHOS from `.config/ci/pipeline.cue` and the verification
model parameters; the contract tests compare the whole parsed document with the accepted
structure. Any construct outside this subset raises, so a layout or syntax change fails the
test instead of being silently skipped.
"""


def _scalar(text):
    if text == "{}":
        return {}
    if text == "[]":
        return []
    if len(text) >= 2 and text[0] == '"' and text[-1] == '"':
        return text[1:-1]
    if text in ("true", "false"):
        return text == "true"
    if text.isdigit():
        return int(text)
    return text


def _split_key(content):
    if content.startswith('"'):
        end = content.find('"', 1)
        if end == -1 or content[end + 1 : end + 2] != ":":
            return None
        return content[1:end], content[end + 2 :].strip()
    for index, character in enumerate(content):
        if character == ":" and (index + 1 == len(content) or content[index + 1] == " "):
            return content[:index].strip(), content[index + 1 :].strip()
    return None


def _parse_block(lines, index, indent):
    if lines[index][1].startswith("-"):
        return _parse_sequence(lines, index, indent)
    return _parse_mapping(lines, index, indent)


def _parse_mapping(lines, index, indent):
    result = {}
    while index < len(lines) and lines[index][0] == indent:
        content = lines[index][1]
        if content.startswith("-"):
            raise ValueError(f"unexpected sequence item: {content}")
        split = _split_key(content)
        if split is None:
            raise ValueError(f"unexpected mapping line: {content}")
        key, rest = split
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        if rest:
            result[key] = _scalar(rest)
            index += 1
        else:
            index += 1
            if index < len(lines) and lines[index][0] > indent:
                result[key], index = _parse_block(lines, index, lines[index][0])
            else:
                result[key] = None
    if index < len(lines) and lines[index][0] > indent:
        raise ValueError(f"unexpected indentation: {lines[index][1]}")
    return result, index


def _parse_sequence(lines, index, indent):
    items = []
    while index < len(lines) and lines[index][0] == indent and lines[index][1].startswith("-"):
        content = lines[index][1][1:].strip()
        split = _split_key(content)
        if content == "":
            index += 1
            if index >= len(lines) or lines[index][0] <= indent:
                raise ValueError("sequence item has no block")
            value, index = _parse_block(lines, index, lines[index][0])
            items.append(value)
        elif split is None:
            items.append(_scalar(content))
            index += 1
        else:
            key, rest = split
            item = {}
            if rest:
                item[key] = _scalar(rest)
                index += 1
            else:
                index += 1
                if index >= len(lines) or lines[index][0] <= indent:
                    raise ValueError(f"sequence item key has no block: {key}")
                item[key], index = _parse_block(lines, index, lines[index][0])
            while index < len(lines) and lines[index][0] > indent:
                if lines[index][0] != indent + 2:
                    raise ValueError(f"unexpected indentation: {lines[index][1]}")
                more, index = _parse_mapping(lines, index, indent + 2)
                for name, value in more.items():
                    if name in item:
                        raise ValueError(f"duplicate key: {name}")
                    item[name] = value
            items.append(item)
    if index < len(lines) and lines[index][0] == indent:
        raise ValueError(f"unexpected line: {lines[index][1]}")
    return items, index


def parse_projection(text):
    lines = []
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        stripped = raw.lstrip(" ")
        indent = len(raw) - len(stripped)
        if stripped != stripped.rstrip():
            raise ValueError(f"trailing whitespace: {raw}")
        lines.append((indent, stripped))
    if not lines:
        raise ValueError("empty projection")
    document, index = _parse_block(lines, 0, lines[0][0])
    if index != len(lines):
        raise ValueError(f"unparsed line: {lines[index][1]}")
    return document
