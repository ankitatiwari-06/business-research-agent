# Business research agent (no API key)

Give it a business name. It plans searches, reads public pages, and writes a short cited
brief: what they sell, who their customers are, online presence, 3 growth ideas, and what
it could not verify.

It runs on your computer with a local model through [Ollama](https://ollama.com).
Search uses DuckDuckGo, so no API key is needed.

## Setup
1. Install Python 3.10+ and Ollama.
2. Download the model (several GB): `ollama pull qwen3.5:4b`
3. Install the packages: `pip install -r requirements.txt`

On Windows, if `pip` or `python` is not recognised, use `py -m pip` and `py`.

## Run
    python agent.py "Blue Tokai Coffee Roasters" --hint India --website bluetokaicoffee.com

| Option | What it does |
|---|---|
| `--hint` | City or country, to pick the right business |
| `--website` | Optional. Reads the company's own pages first and lists its social links |

The brief is saved as `<business-name>-brief.md`. To use a different model, set `AGENT_MODEL`.

## How it works
1. Reads the company website, if you give one.
2. Plans web searches for whatever is still missing, then reads the results.
3. Extracts claims, each with a quote from the page.
4. Checks every claim and writes the brief.

## Checks on claims
Claims written by the model reach the brief only if:
- the quote appears on the page the agent read,
- every number in the claim appears in the quote,
- a second model pass agrees the quote supports the claim.

Social links are read directly from the website's HTML by code.
Claims that fail are listed under "Could not verify".

## Limits
- A small local model misses facts and makes mistakes. Open the sources before relying on a brief.
- A passing claim means a page says it, not that it is true or current.
- Free search can be rate limited or return nothing.
- PDFs, JavaScript-only pages and blocked sites are not read.

## Test (offline)
    python test_agent.py
