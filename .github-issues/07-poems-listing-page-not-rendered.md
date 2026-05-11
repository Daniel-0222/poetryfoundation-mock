### 描述

The original Poetry Foundation poems listing page has a distinctive layout with a hero banner, a search bar, and a "Featured Poems" section showing Poem of the Day and Audio of the Day. The mock has the backend route but no rendered page.

### 复现步骤

1. Navigate to `/poems`
2. Observe the page

### 期望行为

The poems listing page should display:
- A dark hero banner with "Poems" title and an "Explore Poems" link
- A search bar labeled "Search by Poem or Poet"
- A "Featured Poems" section with Poem of the Day, Audio of the Day, and additional featured poem cards showing titles, authors, and text excerpts
- Pagination for browsing all poems

### 实际行为

The page does not render because the template is missing.
