### 描述

The original Poetry Foundation poets listing page has a hero section, featured poets with a tabbed interface, and related poems for each poet. The mock has the backend route but no rendered page.

### 复现步骤

1. Navigate to `/poets`
2. Observe the page

### 期望行为

The poets listing page should display:
- A hero section with "Poets" title and an "Explore Poets" link
- A "Featured Poets" section with a tabbed interface showing poet names as tabs
- When a poet tab is selected: the poet's name, birth/death years, biography text, and related poems shown on the right side
- Pagination for browsing all poets

### 实际行为

The page does not render because the template is missing.
