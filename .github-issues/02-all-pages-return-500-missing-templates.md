### 描述

Every page on the site returns a 500 Internal Server Error because none of the HTML templates exist. The `templates/` directory and `templates/partials/` subdirectory are both empty.

### 复现步骤

1. Start the application (after fixing the seed_data issue)
2. Navigate to the homepage at `/`
3. Navigate to `/poems`, `/poets`, `/search`, `/collections`, `/articles`, or any other page

### 期望行为

Each page should render with proper HTML layout, styling, and content matching the Poetry Foundation website design — including the header with navigation, main content area, and footer.

### 实际行为

Every route returns a `jinja2.exceptions.TemplateNotFound` error because none of the 11 referenced templates have been created (index.html, poems.html, poem_detail.html, poets.html, poet_detail.html, search.html, collections.html, collection_detail.html, articles.html, article_detail.html, 404.html).

### 补充信息

The templates/ and templates/partials/ directories exist but are completely empty.
