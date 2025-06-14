A few things:
- I like 80 as the line length limit, not 120. (I can see a point for a longer limit in actual statements, which may be what you meant, but for comments, 80 is (IMO) better.)
- "&amp;foo;" should probably be rewritten as "foo();" unless there's a reason why it needs to remain that way. (And if there's a reason, it should be explained in code.)
- There should be a reference for &lt;LJFUNC&gt; function interface definitions. Or a decision to do away with them. If we keep them, adding them should probably be an ongoing clean-up task.