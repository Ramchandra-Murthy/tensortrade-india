# Dependency policy

The repository currently declares only the development-tool dependencies in
`pyproject.toml`. The official TensorTrade runtime dependency is deliberately
not installed from an unpinned branch.

Before adding it, the project must:

1. Identify and record the exact upstream TensorTrade commit to use.
2. Reconcile the upstream README, compatibility guide, setup metadata, and
   example requirements.
3. Test installation on the target Windows environment and in CI.
4. Record the resolved Python, TensorFlow, NumPy, pandas, Gymnasium, and
   optional Ray/RLlib versions.

Do not install `master` or another moving branch as a reproducible dependency.
Do not silently substitute a fork or a locally recreated TensorTrade package.
