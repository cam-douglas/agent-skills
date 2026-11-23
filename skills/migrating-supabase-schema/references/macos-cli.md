# Supabase CLI on macOS

On some managed Macs, Gatekeeper rejects the `supabase` binary downloaded from GitHub releases, and the kernel kills it. The only output is `zsh: killed`. Neither `xattr` nor `codesign` fixes this on its own. Homebrew's copy may also be out of date, and upgrading it can need admin rights on `/opt/homebrew`.

What works is running the CLI through npm, pinned to a version, from a shell function in `~/.zshrc` (and in `~/.zlogin` for login shells):

```zsh
supabase() { command npx --yes supabase@<version> "$@"; }
```

Suggest this to the user rather than editing their shell files yourself.

- When upgrading, bump the pinned version on purpose: https://github.com/supabase/cli/releases.
- To check it worked, run `type supabase`, which should report a function, then `supabase --version`.
- The trade-off is a slower start than a native binary.
