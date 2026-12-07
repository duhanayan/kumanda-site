# Code signing policy

Effective date: **December 7, 2026**

Kumanda's Windows desktop app is being set up for free code signing by
[SignPath.io](https://signpath.io), with a certificate from
[SignPath Foundation](https://signpath.org). The application is in progress; until it is approved,
Windows releases are unsigned and Windows may show a SmartScreen warning. Once approved, Windows
releases will carry this notice:

**Free code signing provided by [SignPath.io](https://signpath.io), certificate by
[SignPath Foundation](https://signpath.org).**

## What gets signed

Only release builds of the desktop app from the public
[kumanda-server](https://github.com/duhanayan/kumanda-server) repository are signed. They are built
by GitHub Actions from a version tag, so every signed file can be traced back to the exact source code
it was built from. Builds made on a developer's own computer are never signed.

## Team roles

- **Committers and reviewers:** [Duhan Ayan](https://github.com/duhanayan)
- **Approvers:** [Duhan Ayan](https://github.com/duhanayan)

Every signing request is approved by hand before a release is signed. Everyone with these roles uses
multi-factor authentication on GitHub and SignPath.

## Privacy

This program will not transfer any information to other networked systems unless specifically
requested by the user or the person installing or operating it, with the exceptions listed in the
[privacy policy](privacy.html#internet-connections-made-by-the-desktop-app): checking GitHub for
updates and downloading game mode names from CommunityDragon. Neither request contains personal data.

## Reporting a problem

If you find a signed file that you think wasn't built from this project's source, or another problem
with the signing, please open an issue on [GitHub](https://github.com/duhanayan/kumanda-server/issues).
