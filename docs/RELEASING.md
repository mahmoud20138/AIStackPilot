# Publishing AIStackPilot

Use a clean checkout with Node 24, npm 11.5.1 or newer, and Python 3.10+. Check the license in package.json before distributing the project. It currently says UNLICENSED.

## First publication

Check npm ownership and name availability before publishing. Run the following checks and inspect the file list. The offline check installs only the launcher into a temporary directory and runs its help command.

```sh
python -m unittest discover -s tests
npm test
npm run check:package
npm pack --dry-run --ignore-scripts
```

If the package does not exist yet, sign in through the npm CLI and publish from the reviewed checkout. This makes the package public. Complete any npm authentication prompts directly with npm.

```sh
npm login
npm whoami
npm publish --ignore-scripts --access public
npm view aistackpilot version repository.url
```

## Subsequent releases

In the npm package settings, configure a [GitHub Actions trusted publisher](https://docs.npmjs.com/trusted-publishers/) with owner `mahmoud20138`, repository `AIStackPilot`, workflow `publish.yml`, and no environment. No npm token belongs in this repository.

1. Update the version in package.json (currently `0.3.0`). Commit and wait for cross-platform tests to pass.
2. Publish a stable GitHub release from that commit with a matching tag, for example `v0.1.2` for version `0.1.2`. Use a new version for every publication.
3. Check the Publish npm package run in Actions. It validates the tag, runs tests and checks the packed CLI before publishing with provenance. Pushes, draft releases and prereleases do not publish.
4. Verify the version and repository with `npm view aistackpilot version repository.url` before announcing the release.
