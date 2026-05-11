### 描述

The original Poetry Foundation search page features a rich filter sidebar with expandable categories (Subjects, Occasions, Holidays, Poetic Terms, Emotions) and a "Limit By" section (Audiences). The mock backend has basic text search but the filter UI is much simpler than the original.

### 复现步骤

1. Navigate to `/search?query=love`
2. Look at the filter options available

### 期望行为

The search page should display:
- Search results on the left side of the page
- A "FILTER BY" sidebar on the right with expandable sections:
  - Subjects
  - Occasions
  - Holidays
  - Poetic Terms
  - Emotions
- A "LIMIT BY" section with:
  - Audiences
- A newsletter sign-up area below the filters

The mock backend only supports filtering by a single "subject" field and doesn't have the full taxonomy of filters.

### 实际行为

The search page does not render (missing template), and even if it did, the backend only supports a single subject filter rather than the full set of filter categories.
