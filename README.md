# ZenTao commit gate validation

This public test repository contains only synthetic code and work-item IDs.

The protected `test` branch requires a pull request and the `zentao-work-item` check. Each commit in the pull request must contain a ZenTao work-item marker for a requirement or bug. The marker can appear anywhere in the commit message. Use the actual ZenTao requirement or bug ID associated with the current branch. The numbers 1001 and 2002 are examples of the required format.

```
ZenTao: ZT-STORY:1001
```

```
ZenTao: ZT-BUG:2002
```

The validation checks the type and numeric format. The examples are synthetic and are never looked up in a ZenTao instance.
