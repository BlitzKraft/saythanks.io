# ☼ The 'Say Thanks' Project

[![saythanks](https://img.shields.io/badge/say-thanks-modal.svg)](https://saythanks.io/to/lifebalance&saythanks)
[![Uptime CI](https://github.com/BlitzKraft/saythanks.io/workflows/Uptime%20CI/badge.svg)](https://github.com/BlitzKraft/saythanks.io/actions/workflows/uptime.yml)

## Spreading Thankfulness in Open Source™

[**saythanks.io**](https://saythanks.io/) will provide a button/link for use by open source projects, to encourage users to send a simple _thank you_ note to the creator (or creators) of that project.

This simple button/link can be added to READMEs and project documentation.

The author can then enjoy a nice inbox (ideally) filled with very small, thoughtful messages from the happy users of the software they enjoy to toil over.

## Recent Improvements

- **Email Delivery Provider Updated:** Migrated transactional email delivery from SendGrid to MailerSend for improved deliverability, modern API support, and more reliable service. This change addresses recent deliverability issues and leverages MailerSend’s robust features for transactional messaging.
- **Localized Placeholder Names:** Added an option to generate Indian-style placeholder names in the note submission form (alongside the existing American-style names), via a `?name_style=indian` URL option.
- Learn more here (https://github.com/mailersend/mailersend-python?tab=readme-ov-file#send-a-template-based-email)
- **Versatile Markdown Editor:** Added a powerful and user-friendly markdown editor (Toast UI Editor) for thank you note writing, featuring live preview and enhanced formatting options for users.
- Codebase has been prettified and refactored for maintainability.
- Improved CSRF protection and message inbox aggregation for users/projects.
- Hosting migrated to [KGiSL](https://www.kgisl.com) (was Heroku); CloudFlare continues for SSL termination.
- Unnecessary files and legacy configs cleaned up.
- UI and UX improvements, including updated button colors.
- Enhanced documentation and developer setup instructions.
- Ongoing improvements to authentication (Auth0, OAuth2).

## Implementation Concepts

### ☤ The Basics

- Send an email when a new message of thankfulness is submitted([CSRF](https://en.wikipedia.org/wiki/Cross-site_request_forgery) enabled).
- Inbox page for each user/project with simple aggregation of messages (private).

### ☤ The Architecture

- Flask for API and Frontend, single application
- Auth0 for credential storage (done, OAuth2 in progress)
- Heroku for Hosting (done!)
  - now hosted at [KGiSL](https://www.kgisl.com)
- CloudFlare for SSL termination (done!)
- GitHub account creation, as well as password-less email accounts

## Intended Collaborators

- Erin "The X" O'Connell (Python)
- Tom "The Pythonist" Baker (JavaScript)
- Tom "Sea of Clouds" Matthews (Logo and Graphic Design)
- Kenneth "Your Name Here Instead, Idan?" Reitz (Frontend Design)

## Random Inspirational Links

- [Say Thanks for Package Control](https://packagecontrol.io/say_thanks)
- [Random 'Thanks' Issue on GH](https://github.com/foxmask/wallabag_api/issues/1)

## Initial Setup for Development

- Refer to [docs](/docs/README.md)
- [Run the optional Android and iOS browser checks](docs/mobile-testing.md)
