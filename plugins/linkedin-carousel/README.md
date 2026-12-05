# LinkedIn carousel (Lexamor Partners)

- **lexamor-carousel**: turns one article into an illustrated carousel PDF (at most 10 slides) with a caption.
- **post-carousel**: prepares the Gmail draft that posts it. Oscar presses Send.
- **carousel-pipeline**: how the whole chain works, how to check it, and how to rebuild it.

Not inside the plugin: the Make scenario itself, the two scheduled tasks, the connections, the API token and the publisher email address. Those stay in your accounts.

## Install

In Claude Code (2.1.275 or later):

```
/plugin install linkedin-carousel --marketplace ogbodoscar-cell/claude-skills-portfolio
```

On older versions, add the marketplace first with `/plugin marketplace add ogbodoscar-cell/claude-skills-portfolio`, then run `/plugin install linkedin-carousel@oscar-ogbodo-skills`. For claude.ai, see the main README.
