### 描述

The original Poetry Foundation website has a search icon (red magnifying glass) in the top-right corner of the header that expands into a search bar when clicked. The mock has a search backend route but no visible search entry point in the UI.

### 复现步骤

1. Open any page on the site
2. Look for a way to initiate a search

### 期望行为

- A red search icon should be visible in the top-right header area on all pages
- Clicking it should reveal a search input field
- On the Poems page specifically, there should also be a dedicated "Search by Poem or Poet" search bar in the hero area

### 实际行为

No search icon or search bar is visible in the header. The `/search` route exists in the backend but there is no UI to access it.
