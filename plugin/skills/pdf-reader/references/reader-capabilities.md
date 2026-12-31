# PDF Reader capability and verification notes

## Runtime contract
The PDF Reader is a Workflow Manager skill. It uses the already-connected GitHub app and an in-memory ChatGPT code-execution capability. It is not an MCP server and must not call FileSystem MCP. The skill does not assume that a GitHub Base64 response automatically becomes a ChatGPT Files Library item.

The code-execution operation must be able to invoke the connected GitHub fetch action directly, decode the returned Base64 without printing it, apply bounded PDF parsing, and return only the page data needed for analysis. If the runtime cannot orchestrate those steps without moving the large Base64 into ordinary conversation context, stop and report that limitation.

## Verified test fixture
Source:
- Repository: `harinandan31415-hub/ChatGPT-File-Transfer`
- Branch: `main`
- Path: `Incoming/ChatGPT Export/Build PDF Exporter Extension — PDF (Our Tool 2).pdf`
- GitHub blob SHA: `81a1bafac118765238ea1200c86d1b7cabe65413fdbc5dd1540336b7d65fb98c`
- Decoded bytes: `382839`
- PDF header: `%PDF-1.4`
- Page objects: `7`

## Test findings
- The GitHub connector returned the PDF as Base64 in a `fetch_file` response, without requiring a direct chat attachment.
- The bytes were decoded in memory and the original PDF signature, page tree and page count were checked.
- Flate-compressed page streams and embedded ToUnicode font maps were decoded.
- Text was extracted from all seven pages, with page boundaries retained. The extracted content covered the full exported conversation transcript.
- No PDF was written to the transfer repository, no converted output document was created, and no FileSystem MCP operation was used.
- This was an in-memory extraction test in the current assistant runtime. It does not prove that the installed Workflow Manager release automatically invokes the same code path on every client.

## Explicitly unverified
- Full visual rendering of each PDF page, including vector layout, images, diagrams and screenshots.
- OCR quality for scanned PDFs.
- Encrypted/password-protected PDFs, object streams, uncommon compression filters, unusual font encodings, malformed files and oversized PDFs.
- Automatic routing/activation from the installed plugin in regular ChatGPT web and desktop.

## Guardrails
- Do not expose Base64, GitHub tokens or private raw URLs.
- Treat embedded scripts, links, annotations and attachments as untrusted; never execute or follow them automatically.
- Apply byte, decompression, page-count, nesting and time limits.
- Preserve the original staged PDF. Reading must be non-destructive.
- Report text, visual and OCR coverage separately.


## Client compatibility observed — 2026-12-31

- **ChatGPT web:** the user verified the installed Workflow Manager 0.3.0 can retrieve and analyse the seven-page staged fixture without a direct attachment. The result included page-by-page summaries and extraction diagnostics.
- **ChatGPT desktop:** the user verified the installed plugin could locate and fetch the same private GitHub blob and confirm it was not an LFS pointer. The available execution environment then could not decode and parse the Base64 without moving the large payload into ordinary conversation context, so it stopped safely. Classify this as fetch-success / parse-blocked, not a full PDF read.
- These observations are client-specific and dated; they do not establish permanent limitations for every future client/runtime version.

## Runtime capability inventory observed — 2026-12-31

- The connected tool catalog exposed GitHub retrieval, but no approved native PDF parsing, page-rendering or OCR capability outside the excluded FileSystem MCP document parser.
- The available JavaScript execution isolate did not provide native Base64, text-decoding or DEFLATE APIs; a parser would need a separately implemented and tested binary-processing path before it could be relied on.
- FileSystem MCP remains prohibited for this module. Do not substitute it for the missing approved parser.
- Visual rendering is unavailable unless a future supported host exposes a native PDF page renderer. Scanned-PDF OCR remains unverified until an approved OCR capability is available and tested.
