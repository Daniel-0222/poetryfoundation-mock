### 描述

The original Poetry Foundation website has an audio ecosystem — poems can have audio recordings, there is an "Audio of the Day" feature, and a Podcasts section accessible from the Features menu. The mock has a `has_audio` boolean on poems but no audio playback infrastructure.

### 复现步骤

1. Navigate to a poem that has audio (`has_audio=True`)
2. Try to play the audio

### 期望行为

- Poems with audio should display a play button (red circle with play icon) next to the poem title
- Clicking the play button should play an audio recording of the poem
- The poems listing page should show an "Audio of the Day" section
- The Features menu should include a "Podcasts" link leading to podcast content

### 实际行为

The `has_audio` flag exists in the database but there is no audio file storage, no audio player component, and no podcast route. Audio functionality is entirely non-functional.
