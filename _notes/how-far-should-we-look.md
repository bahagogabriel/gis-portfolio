---
{
  "title": "How far should we look?",
  "order": 5,
  "category": "Spatial analysis",
  "topic": "Environmental screening",
  "reading_time": 3,
  "summary": "Five times the distance means twenty-five times the area. See why the radius you choose can change the story a map tells about a location.",
  "cover": "/assets/spatial-notes-buffer-radius-preview.jpg",
  "cover_alt": "An illustrative landscape with three concentric circles of 1, 3 and 5 km radii, drawn to relative scale.",
  "cover_caption": "Conceptual illustration, not a real project site or land-cover map. The circles are drawn to relative scale.",
  "social_image": "/assets/spatial-notes-buffer-radius-preview.jpg",
  "social_image_alt": "How far should we look? Five times the distance, twenty-five times the area. Three concentric screening buffers.",
  "published_on": "2026-12-26",
  "intro": "If I asked you to look at everything within 5 km of a location instead of 1 km, how much more ground would you be examining?\n\nFive times as much? Interestingly, it's twenty-five times as much. A seemingly small decision about distance can change an environmental assessment quite significantly.",
  "sections": [
    {
      "heading": "Why the difference is so large",
      "text": "In GIS, a buffer is an area drawn at a defined distance around a feature. A circular buffer around a point has an area of πr², where r is the radius. Increase the radius by three, and the area grows by nine; increase it by five, and it grows by twenty-five.",
      "cards": [
        {
          "value": "3.14 km²",
          "label": "1 km radius · reference area"
        },
        {
          "value": "28.27 km²",
          "label": "3 km radius · 9× the reference area"
        },
        {
          "value": "78.54 km²",
          "label": "5 km radius · 25× the reference area"
        }
      ],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": "These are approximate areas of ideal circles, before clipping to study boundaries or accounting for missing source data."
    },
    {
      "heading": "The site hasn't moved — the question has",
      "text": "Imagine a proposed project site surrounded by farmland. A 1 km buffer might primarily capture agricultural land, while a 5 km buffer could include settlements, wetlands, forest or a river. Neither result is necessarily wrong: they describe different areas.\n\nThe larger circle can reveal regional context that the smaller one misses. But larger isn't always better. For example, a stream could carry water or pollutants beyond any chosen radius, so a catchment or downstream analysis may be more useful than a simple circular buffer. The appropriate boundary depends on the process and decision being investigated.",
      "cards": [],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": ""
    },
    {
      "heading": "Putting the idea to work in PetroScreen NG",
      "text": "In PetroScreen NG, my browser-based environmental desk-screening research pilot, visitors can choose any supported location in nine Niger Delta states and compare 1, 3 or 5 km screening distances.\n\nThe tool uses ESA WorldCover 2021 land-cover data and JRC historical surface-water occurrence from 1984–2024 to characterize mapped surroundings. Try the same point at different radii: the location remains fixed, but the landscape included in the calculation can change.",
      "cards": [],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": "The radius is a screening distance, not a legal setback or predicted impact zone. The source dates matter, and historical water occurrence is not a flood probability. These maps help guide field investigation; they do not replace it."
    }
  ],
  "takeaway": "A location is only part of a spatial question. Sometimes the most important decision is deciding how far to look.",
  "sources": [
    {
      "label": "Explore PetroScreen NG and test different screening radii",
      "url": "https://bahagogabriel.com/petroscreen/"
    },
    {
      "label": "Read the PetroScreen NG project overview and methodology",
      "url": "https://bahagogabriel.com/projects/petroscreen-ng.html"
    }
  ]
}
---
