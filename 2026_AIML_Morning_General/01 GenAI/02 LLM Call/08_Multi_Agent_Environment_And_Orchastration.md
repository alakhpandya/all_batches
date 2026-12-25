# Why we need multi agent architecture

- Imagine we are running a software company in which we need to do following tasks to complete a project
    - Drafting SRS document
    - Figma design
    - Frontend 
    - Database
    - Backend
    - Deployment
    - Testing
    - Debugging
    - Mobile app development
    - Mobile app testing and debugging
    - Mobile app deployment
- In a regular IT company there are different teams dedicated for these tasks
- We want to deligate all these tasks to AI, **should we use a single agent to perform all these tasks one by one or should we use different agents for different tasks?**

## Using multiple different agents

- Advantages:
    - Different LLMs may be expert in different types of task (which we can identify using `model evals`). By using multi-agent architecture, we may combine their individual expertise.

- Limitations:
    - A communication channel is needed.