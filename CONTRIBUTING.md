# Help a merchant finish a COD queue

## Test the workflow

Use **Try sample orders** with a narrow screen. Review a draft, change a status, export progress and reimport the file. Tell us which step felt confusing via [the testing thread](https://github.com/theroshanshow/markam-shopify-cod/issues/3). No account is needed to run the tool. GitHub sign-in is required to post feedback.

## Make a change

1. Look at [open issues](https://github.com/theroshanshow/markam-shopify-cod/issues). If you are working on one, a short comment helps others avoid duplicate work.
2. Fork the repo and create a branch. Open index.html directly in a browser. Keep runtime code dependency-free and usable offline.
3. Reproduce the issue with invented data. Keep imports local and WhatsApp drafts opt-in. Do not add analytics or automatic sending.
4. Run `node test.mjs`. For interface changes, follow the Playwright instructions in the README or describe your manual browser checks. Test at 360px and desktop widths.
5. Open a pull request linking the issue. Explain what changed for a merchant, what you tested and any limitations. Mention if a test could not run.

## Keep customer data private

Never submit a real CSV, contact details, credentials, order IDs, or screenshots of a live shop. Use built-in examples. Do not publish a security exploit or any customer information in public issues.
