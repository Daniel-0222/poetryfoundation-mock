### 描述

The site has no CSS stylesheets, so even if templates were added, the pages would appear completely unstyled. The original Poetry Foundation website has a distinctive visual design with a red-and-black color scheme, serif typography for headings, and specific layout patterns.

### 复现步骤

1. Start the application
2. Open any page in a browser
3. Observe the lack of styling

### 期望行为

The site should have CSS that reproduces the Poetry Foundation visual style, including:
- Red and black color scheme for headings and labels
- Serif fonts for poem titles and article headings
- Proper grid/column layouts for content cards
- Hero banners on listing pages (e.g., Poems, Poets)
- Responsive design for different screen sizes

### 实际行为

The `static/css/` directory is empty. No stylesheets exist in the project.

### 补充信息

The original site uses a recognizable design with red accent color (#D13239), black text, and clean typography. The mock should approximate this look.
