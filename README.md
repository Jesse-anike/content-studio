# CONTENT STUDIO — AI Content Repurposing Workspace

ContentStudio helps creators and small businesses turn one article, announcement, or case study into a LinkedIn post, an X thread, and a short-video script.

## Features
- Create a compact content brief from source text.
- Generate three channel-specific drafts with an OpenAI-compatible model.
- Keep source claims in view to reduce embellishment.
- Offer a quick offline outline when no model API is configured.

## Run
```bash
python -m unittest discover -s tests -v
python main.py brief samples/article.txt
python main.py repurpose samples/article.txt --ai --audience "small business owners"
```
Set `AI_API_KEY`, optionally `AI_API_BASE_URL` and `AI_MODEL`, for drafts. It does not publish automatically; verify claims, permissions, and platform requirements before posting. Python 3.10+.

Author: Anike-Moses Melie Jesse. MIT License.
