---
{
  "title": "Is a smarter model always a better model?",
  "order": 3,
  "category": "Data science",
  "topic": "Machine learning",
  "reading_time": 3,
  "summary": "A surprisingly simple benchmark beat machine learning in a Bayelsa oil-spill study. What does that teach us about building models?",
  "cover": "/assets/notes-traffic.svg",
  "cover_alt": "Conceptual overhead drawing of roads with different amounts of traffic",
  "cover_caption": "Illustrative traffic example, not observed traffic data or a geographic map.",
  "social_image": "/assets/spatial-notes-models-preview.jpg",
  "social_image_alt": "Bayelsa benchmark comparison: average precision 0.2417 for the recent count and 0.1900 for logistic machine learning.",
  "published_on": "2026-12-13",
  "intro": "Imagine trying to predict which roads will be congested tomorrow. You could build a sophisticated machine-learning model with dozens of variables, or start with one simple question: which roads have been congested repeatedly in the recent past?\n\nThat second approach might sound almost too simple. But a straightforward benchmark can be surprisingly difficult to beat.",
  "sections": [
    {
      "heading": "A lesson from Bayelsa",
      "text": "While exploring historical oil-spill records in Bayelsa State, I compared a logistic machine-learning model with a baseline based on the number of documented incidents in each 300 m analysis cell during the preceding three years.\n\nBoth approaches were evaluated using rolling annual holdouts from 2016 to 2018, with each test using only earlier information. The comparison used average precision (AP), which summarizes how well a model ranks positive cases in a dataset where they are rare. Higher values are better; these are not accuracy percentages.",
      "cards": [],
      "chart_title": "Which approach ranked later documented incidents better?",
      "chart_note": "Rolling annual holdouts, 2016–2018. Source: Bayelsa documented spill recurrence study, G12R3 scientific report.",
      "chart_max": 0.3,
      "bars": [
        {
          "label": "Recent three-year incident count",
          "value": 0.2417
        },
        {
          "label": "Logistic machine learning",
          "value": 0.19
        }
      ],
      "after": ""
    },
    {
      "heading": "What the result actually means",
      "text": "Recent documented incidents carried useful information about later reports. That does not mean machine learning is ineffective, nor does it demonstrate that either approach can reliably predict the next physical spill. Unknown or unreported spills are not observable zeros, and performance at previously unrecorded locations was weak.\n\nThe takeaway applies to almost any modelling problem. Establish a simple baseline, test competing methods against genuinely unseen data, and only add complexity when it improves the result.",
      "cards": [],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": ""
    }
  ],
  "takeaway": "A more complicated model isn't necessarily a better model. Let the evidence decide.",
  "sources": [
    {
      "label": "Explore the interactive Bayelsa Evidence Atlas",
      "url": "https://bahagogabriel.github.io/bayelsa-evidence-atlas/"
    },
    {
      "label": "Read the scientific report",
      "url": "https://github.com/bahagogabriel/bayelsa-evidence-atlas/blob/main/G12R3_Scientific_Report.md"
    }
  ]
}
---
