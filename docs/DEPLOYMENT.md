# Deployment and verification / 部署与测试

## GitHub Pages

This package targets `machine001-code/fsim-living-wall-street` as a separate project from BSIM.

1. Create an empty repository at [GitHub New Repository](https://github.com/new), owner `machine001-code`, name `fsim-living-wall-street`. Choose visibility; a public repository is normally needed for free GitHub Pages. Do not initialize it with a README if pushing the package as an existing commit.
2. Upload the package contents (not the outer directory), including `index.html`, `src/`, `tests/`, `docs/`, and `.nojekyll`, to branch `main`. The Git CLI method below is recommended for preserving all dotfiles and directories.
3. In repository **Settings → Pages → Build and deployment**, choose **Deploy from a branch**, branch `main`, folder `/(root)`, and Save. No custom workflow, token, server or secret is required.
4. Wait for GitHub to complete its deployment and confirm the published URL in Pages settings. The intended URL is `https://machine001-code.github.io/fsim-living-wall-street/`.
5. Verify the site in a fresh browser: load the home page, create a character, complete recruitment, advance a quarter, refresh, export and re-import a JSON save. Check both languages and mobile layout.

Local browser storage is scoped to the site origin. Existing local-file saves do not automatically appear on the GitHub Pages site; export and import JSON.

## Git CLI option

From the extracted package directory, with GitHub CLI installed and authenticated as `machine001-code`:

```sh
gh auth status
git init -b main
git add .
git commit -m "Initial FSIM release v1.0.0"
gh repo create machine001-code/fsim-living-wall-street --public --source=. --remote=origin --push
```

Only run the final command if the repository does not already exist and public visibility is intended. For an existing empty repository, instead use `git remote add origin https://github.com/machine001-code/fsim-living-wall-street.git` followed by `git push -u origin main`. Do not force-push over an existing project. Enable Pages separately in the browser.

## Verification

The build uses only Node.js standard library modules:

```sh
node build.js
npm run check:build
npm test
npm run test:labs
```

The consolidated 1.0 release includes 24 engine test files and historical synthetic save fixtures. `TEST-RESULTS.txt` records the development verification and repository-packaging checks. For an optional browser test, install Python Playwright in a virtual environment and use Chromium:

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/release-v1-browser.py alpha
python tests/release-v1-browser.py buyout
python tests/release-storage-browser.py
# Other UI roles: multi, ma, vc, strategy, audit
```

The current release browser tests use `/usr/bin/chromium`; adapt that executable path for your environment. Test screenshots default to `qa-output/`, which is ignored by Git. The laboratory browser test uses injected storage rather than native browser storage. Historical browser tests are preserved for reference; they may use earlier UI selectors and need adaptation. Confirm native storage and Pages behavior manually after deployment.

## Development practice

Keep the standalone build and modular source synchronized. When adding a model, test permission guards, AP/cost accounting, deterministic replay and save migration. Export old saves before upgrading. Use a topic branch for future major changes. This initial repository uses branch-based Pages instead of a custom deployment workflow.

## Online acceptance (not yet performed)

Run the standalone build in an ordinary browser on a stable origin. Confirm that native localStorage survives a full reload, browser close/reopen, language change, slot switch and a partially answered recruiting interview. Export from each slot and import on the Pages origin. Verify all links and the printable CV. The simulated-storage failure tests do not substitute for these checks.

### Independent native-storage acceptance script

This script is separate from the injected-storage UI suite. It requires an ordinary browser origin and uses a temporary persistent Chromium profile without replacing localStorage.

```sh
# Terminal 1, from the extracted repository
python -m http.server 8000
# Terminal 2, with Python Playwright installed
FSIM_QA_URL=http://127.0.0.1:8000/ python tests/native-storage-browser.py
# After Pages deployment, set FSIM_QA_URL to its actual URL.
```

You may set `CHROMIUM_PATH` to your Chromium executable. The script checks partial interview recovery, refresh, browser close/reopen, JSON export and import, independent slots and language changes. It must succeed on the actual target origin before declaring the hosted site verified. The current environment blocked both file and HTTP browser navigation (`ERR_BLOCKED_BY_ADMINISTRATOR`); this native check has **not** passed here. The page-injection tests do not substitute for it.

For the newly supported recruitment backup and all-role UI checks (injected storage):

```sh
python tests/recruitment-backup-browser.py
python tests/all-roles-browser.py
```

### Learning, achievements and quest extension

`src/extras.js` is included in the deterministic standalone build. Run `npm test` for the two added engine-side tests (`quests.test.js`, `extras.test.js`). `python tests/extras-browser.py` exercises the new UI and simulated-storage faults. See `docs/QA-1.0-complete.md` for the exact scope. After deploying to a real origin, independently check that tutorial progress, a partially completed quest and career achievement history survive reload/reopening, and that importing a quest JSON into a different quest slot does not change an existing career. The simulated-storage test is not evidence of this native-origin check.
