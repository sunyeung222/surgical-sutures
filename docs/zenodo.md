# Zenodo DOI setup / Zenodo DOI 开通步骤

This repo is prepared for a citable DOI via the GitHub–Zenodo integration
(`.zenodo.json` in the repo root). **No DOI exists yet** — it is minted
only after the steps below and a GitHub release.
本仓已备好 `.zenodo.json`，但 **DOI 尚未产生**，需完成下面步骤并发布 release 后自动生成。

## Steps (repo owner, one time) / 仓主一次性操作

1. Go to https://zenodo.org/ and **Log in with GitHub** (authorize Zenodo
   to access your GitHub account when prompted).
   打开 zenodo.org，用 GitHub 登录并授权。
2. Open https://zenodo.org/account/settings/github/ and flip the toggle
   **ON** for `sunyeung222/surgical-sutures`.
   在 GitHub 联动设置页打开本仓开关。
3. Create a GitHub release (tag `v0.1.0`, notes in
   `docs/release-notes-v0.1.0.md`). Zenodo archives the release snapshot
   automatically and mints a DOI (a concept DOI for all versions plus a
   version DOI).
   在 GitHub 发布 v0.1.0 release，Zenodo 自动归档并生成 DOI。
4. Add the DOI badge to `README.md` and the DOI to `CITATION.cff`
   (`doi:` field) in the next commit.
   把 DOI 徽章加回 README、CITATION.cff。

Notes: enable the toggle **before** publishing the release, otherwise
that release is not archived. Metadata comes from `.zenodo.json`
(creator listed as the GitHub account name only). Code is Apache-2.0;
data/docs CC BY 4.0; third-party records keep their cited sources.
注意：必须先开开关再发 release，否则该版本不会被归档。
