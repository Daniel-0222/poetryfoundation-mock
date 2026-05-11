### 描述

The poem detail page on the original site shows the full poem text with an audio play button, a "Share" button, a "Poem Guide" callout box (when available), and related content. The mock has the backend route but no rendered page.

### 复现步骤

1. Navigate to a poem detail page (e.g., `/poems/1/some-poem-slug`)
2. Observe the page

### 期望行为

The poem detail page should display:
- The poem title in large text
- An audio play button next to the title (for poems with audio)
- "BY [AUTHOR NAME]" as a clickable link to the poet's page
- A "Share" button in the upper right area
- The full poem text with proper line breaks and stanza spacing
- A "This Poem Has a Poem Guide" callout box when applicable
- Related poems by the same author listed below

### 实际行为

The page does not render because the template is missing.
