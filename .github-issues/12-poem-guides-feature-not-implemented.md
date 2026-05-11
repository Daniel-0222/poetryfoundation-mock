### 描述

The original Poetry Foundation website features "Poem Guides" — in-depth educational analyses of specific poems. On poem detail pages, a prominent callout box says "This Poem Has a Poem Guide" with a "View Poem Guide" link. The mock has a `has_poem_guide` field in the Poem model but no route or page to actually display poem guides.

### 复现步骤

1. Navigate to a poem that has `has_poem_guide=True`
2. Look for a way to view the poem guide

### 期望行为

- Poems with guides should display a "This Poem Has a Poem Guide" callout box on their detail page
- Clicking "View Poem Guide" should navigate to a dedicated guide page with educational content about the poem
- A "Poem Guides" link should be available in the "Poems & Poets" navigation dropdown

### 实际行为

The `has_poem_guide` boolean exists in the database model but there is no poem guide route, template, or content system. The feature is non-functional.
