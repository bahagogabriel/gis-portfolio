---
{
  "title": "What can the lights we leave on tell us about ourselves?",
  "order": 6,
  "category": "Remote sensing",
  "topic": "Nighttime lights",
  "reading_time": 3,
  "summary": "Jos, Abuja and Lagos look very different from space at night. How much can we learn about life on the ground from the glow above it?",
  "cover": "/assets/spatial-notes-nightlights-three-cities.png",
  "cover_alt": "Three maps of 2023 annual VIIRS radiance in equal 30 km squares around Jos, Abuja and Lagos, showing different patterns of light on the same colour scale.",
  "cover_caption": "Each square is 30 km across. Lighter colours show more recorded light. Blue-grey marks missing data. Adapted from WorldPop (Woods et al., 2024), 2023 VIIRS data from EOG, CC BY 4.0. Water outlines from Natural Earth.",
  "social_image": "/assets/spatial-notes-nightlights-preview.jpg",
  "social_image_alt": "Jos, Abuja and Lagos after dark: equal scale satellite radiance maps, 2023.",
  "published_on": "2027-01-01",
  "intro": "If you took down all the Christmas lights in Jos tonight, would a satellite notice?\n\nI live in Jos, and I like the idea that something as ordinary as a string of lights outside a shop could be part of a pattern large enough to see from space. But how would I pick out the festive lights from everything else we leave on?",
  "sections": [
    {
      "heading": "Can a satellite pick up a celebration?",
      "text": "In a study of 70 US cities, researchers found that many suburbs brightened more over Christmas and New Year than the city centres did. To spot that change, they compared individual nights and accounted for clouds, moonlight and particles in the air.\n\nThe researchers used a satellite instrument called VIIRS. Its Day/Night Band can pick up faint light from the Earth’s surface. A single reading can include light from homes, shops and street lamps.\n\nSo, would a satellite notice if we took the lights down? Possibly, if enough of us did it at once. To find out, I’d compare clear nights in Jos before, during and after the holidays, allowing for differences in moonlight.",
      "cards": [],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": ""
    },
    {
      "heading": "What caught my eye in Nigeria",
      "text": "For a wider look at how our cities light up, I mapped a 30 km by 30 km square around each city. I used the same colour scale and the average light recorded over the whole of 2023.\n\nStart with **Jos**. Look for the faint clusters just south of the centre and the darker ground around them. Now look at **Abuja**. A bright cluster near the centre extends westwards, with smaller patches beyond it.\n\nIn **Lagos**, my eye goes straight to the gap beside the bright strip in the south. The outline of the lagoon helps explain the shape. The blue-grey area is where the dataset has no reading. If I treated it as zero, I’d be counting missing observations as darkness.",
      "cards": [],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": ""
    },
    {
      "heading": "Would you know if my street had power?",
      "text": "Imagine the power goes out on my street. A filling station nearby switches on its generator and keeps its forecourt lit. A few homes run on inverters. Others are in darkness.\n\nFrom above, the area might still look bright. From my living room, the story could be quite different. That’s why I’d hesitate to use a bright patch on a map to tell you how reliably people there get electricity.",
      "cards": [],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": ""
    },
    {
      "heading": "What I’d check next",
      "text": "If a road grew brighter over several years, I’d look at daytime imagery for new buildings. I’d also check whether someone had simply installed street lights along an existing road.\n\nIf a usually bright area went dark overnight, I’d first check the cloud cover, then compare the timing with local outage reports. And if a market stayed bright long after closing time, a visit could tell me whether traders were still doing business or security lights were on.\n\nIn the Niger Delta, even a gas flare can show up as a bright spot. My [Niger Delta Gas-Flaring Evidence Atlas](https://bahagogabriel.github.io/niger-delta-gas-flaring-atlas/) looks at those sites separately.",
      "cards": [],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": ""
    },
    {
      "heading": "How I made the maps",
      "text": "I used WorldPop’s 2023 Nigeria layer, derived from the Earth Observation Group’s annual VIIRS night lights. I projected each square into its local UTM zone and used one colour scale for all three. The lightest colour covers values of 50 nW/cm²/sr and above. The 100 m grid describes how the data are stored. It doesn’t mean the sensor can distinguish individual buildings.",
      "cards": [],
      "chart_title": "",
      "chart_note": "",
      "chart_max": 1,
      "bars": [],
      "after": ""
    }
  ],
  "takeaway": "If I showed you a night map of your neighbourhood, which bright spot could you explain because you live there?",
  "sources": [
    {
      "label": "WorldPop • Nigeria night lights, 2015–2023",
      "url": "https://hub.worldpop.org/geodata/summary?id=62664"
    },
    {
      "label": "Woods et al. (2024) • Data and citation",
      "url": "https://doi.org/10.5258/SOTON/WP00772"
    },
    {
      "label": "NASA • Holiday lights from space",
      "url": "https://www.nasa.gov/missions/suomi-npp/noaa-nasa-satellite-sees-holiday-lights-brighten-cities/"
    },
    {
      "label": "NASA • How VIIRS sees at night",
      "url": "https://science.nasa.gov/svs/unprecedented-new-look-at-our-planet-at-night/"
    },
    {
      "label": "Natural Earth • Water outlines",
      "url": "https://www.naturalearthdata.com/"
    },
    {
      "label": "Creative Commons • CC BY 4.0",
      "url": "https://creativecommons.org/licenses/by/4.0/"
    }
  ]
}
---
