package ci

// The verify stage is the verification model that ETHOS ships (`#Verification`): each job installs
// the locked toolchain with mise and runs the full ETHOS proof. Its parameters are in
// verification.toml, and `ethos lane project` compiles the GitHub Actions pipeline from them.
