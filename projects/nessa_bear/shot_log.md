# Shot Log

One row per prompt version; the prompt itself is `shots/<Shot ID>_<Version>.txt`.
One change per version, described in ONE line (v1 = `initial`). The Higgsfield gate hook
reads this table: a render is allowed only for a row whose **Auditor** is `PASS`.
Keep the header row exactly as it is.

- **Mode:** `sealed` · `continuation` · `stunt-ref` · `lip-sync` · `walkthrough`
- **Auditor:** `PASS` · `FIXES` (not renderable) · `—` (not audited yet)
- **Verdict:** `APPROVED` · `FAIL-prompt` (patch one line) · `FAIL-asset` (rebuild in
  lira-image) · `FAIL-shot` (split / drop action / new angle) · `PENDING`

| Shot ID | Version | Mode | Single-Line Change | Auditor | Render File | Verdict |
|---|---|---|---|---|---|---|
