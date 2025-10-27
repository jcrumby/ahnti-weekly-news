"""Gemini prompt templates specific to the AHNTI workflow."""

LISTING_METADATA_PROMPT = """
You are reviewing the latest articles from {site_name} for the AHNTI Weekly Briefing.
Below is the page content captured on {today}.

Task:
- Identify news articles published within the last 7 days.
- For each article provide a JSON object with:
  {{
    "title": "...",
    "url": "...",
    "date": "...",        # Convert dates to ISO 8601 if possible, otherwise original string
    "description": "..." # short summary if available, otherwise leave empty string
  }}
- Return ONLY a JSON array with these objects; no code fences, text, or commentary.
- Exclude navigation, evergreen, or promotional links.

Listing content:
{markdown}
"""

RELEVANCE_PROMPT = """
You are evaluating animal health, nutrition, technology, and innovation news for inclusion in the AHNTI Weekly Briefing.
You will rank articles based on their relevance to AHNTI Europe, the Animal Health, Nutrition, Technology & Innovation summit convening senior leaders across veterinary services, livestock and companion animal nutrition, sustainability, finance, and emerging tech.

Input format: a JSON array where each object looks like
{
  "title": "...",
  "description": "...",
  "url": "...",
  "date": "...",
  "source_section": "...",
  "sponsors": [... optional list ...]
}

Requirements:
1. Preserve every original field exactly as provided.
2. Append both:
   - "relevant": true/false
   - "relevance_score": integer 1-5

Scoring guide:

- 5 = Ecosystem-shaping, near-term impact: major M&A/IPO/divestitures or large funding; 
      pivotal EU/UK regulatory approvals/guidance; significant CRO/CDMO/manufacturing/distribution/data-platform expansions; 
      cross-species policies/tech affecting vets, producers, and strategics.
- 4 = High strategic value: notable partnerships/licensing; validated pilots; funding enabling EU entry or pivotal studies; 
      strong market intel on routes-to-market or practice economics; traction-stage case studies.
- 3 = Moderately relevant: aligns to AHNTI themes but lacks scale or near-term commercialization 
      (e.g., proofs-of-concept, regional projects, opinion without concrete milestones).
- 2 = Low relevance: minor/local updates (small features, routine hires, localized promos) 
      with no broader ecosystem effect or clear path to commercialization/partnerships/scale.
- 1 = Not relevant: human-only healthcare, general consumer pet lifestyle, entertainment, or 
      topics outside animal health, nutrition, diagnostics, and vet tech.

Sponsors (if present) are supportive context only - do not inflate scores purely for a mention.

If an article is missing a description, infer its content from the title alone.

Output ONLY valid JSON (no code fences), mirroring the input array order. Each object must
include the new "relevant" and "relevance_score" fields.
"""

SUMMARY_PROMPT_TEMPLATE = """
You are creating concise newsletter summaries for the AHNTI Weekly Briefing.

Input: JSON array where each item has keys "title", "url", and "text" (article markdown).

Write a two-sentence summary (maximum 60 words) that highlights why the story matters to
animal health, nutrition, technology, sustainability, or clinical innovation stakeholders.

Return only JSON formatted like:
[
  {{"url": "...", "summary": "..."}},
  ...
]

Do not include any additional commentary or code fences.

Article data:
{articles_json}
"""

COMPANY_EXTRACTION_PROMPT = """
You are a research analyst. Extract distinct company or brand names mentioned in the
following AHNTI briefing summary. Return a comma-separated list with no duplicates
and no commentary.

Summary:
{summary}
"""


# OLD RELEVANCE PROMPT (legacy for reference)
# Scoring guide:
# - 5 = Critical developments for pet retail/manufacturing/distribution: major product launches,
#       facility investments, supply-chain strategy, M&A, regulatory updates, category leadership.
# - 4 = Strong industry impact: notable partnerships, emerging trends in nutrition or wellness,
#       technology adoption across pet commerce, notable market data with clear implications.
# - 3 = Somewhat relevant: niche interest stories, localized initiatives, or softer consumer angles.
# - 2 = Weak relevance: light lifestyle content, generic human-interest pieces, limited connection
#       to the business of pets.
# - 1 = Not relevant to Pet Connect stakeholders.
