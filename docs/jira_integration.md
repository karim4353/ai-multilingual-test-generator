# Jira Integration (adapter design)

Adapters are provided as templates. All credentials are placeholders in `.env.example`.

Sample curl (placeholder):

```
curl -X GET -H "Authorization: Bearer $[PLACEHOLDER]" "https://your-jira/rest/api/2/search?jql=project=PROJ"
```

TODO: webhook examples and secure proxy patterns.
