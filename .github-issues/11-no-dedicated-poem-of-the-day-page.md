### 描述

The original Poetry Foundation website has a dedicated "Poem of the Day" feature accessible from the navigation menu under "Poems & Poets". The mock does not have a dedicated route or page for this feature.

### 复现步骤

1. Look for a "Poem of the Day" link in the navigation
2. Try to navigate to a Poem of the Day page

### 期望行为

There should be a dedicated `/poem-of-the-day` route that displays:
- The currently featured poem of the day
- The poem's full text
- Author information
- An archive or history of past poems of the day

On the original site, this is a prominent feature accessible from the "Poems & Poets" dropdown menu.

### 实际行为

There is no dedicated Poem of the Day route. The backend does select a random featured poem for the poems listing page, but there is no standalone page for this feature.
