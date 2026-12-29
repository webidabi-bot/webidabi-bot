# Workshop Tool Card Template

Use one card per public tool on the profile README. Keep every field;
honest labels are the house style.

## Card (copy, fill, paste under the right shelf)

```markdown
<table>
<tr>
<td width="260"><a href="https://github.com/webidabi-bot/REPO"><img src="THUMBNAIL" width="240" alt="TITLE screenshot"></a></td>
<td>

### [TITLE](https://github.com/webidabi-bot/REPO)

**JOB IN ONE LINE — what it does for the person, not the implementation.**

Boundary in one line — what it does not do (no backend / no account / read-only).

[▶ Live demo](DEMO-URL) · [Repository](https://github.com/webidabi-bot/REPO) · `SHELF` · `vX.Y.Z · maintained|experiment|frozen`

</td>
</tr>
</table>
```

## Rules

- **Shelves:** Inspect (recorded-state viewers) · Build (workbenches) · Live (everyday utilities). New tool picks one shelf at creation.
- **Thumbnail:** prefer `assets/<tool>.png` in the profile repo (golden-door style); until one exists, use the repo's own screenshot:
  `https://raw.githubusercontent.com/webidabi-bot/REPO/main/docs/screenshots/overview.png`
- **Header:** human title, linked to the repo. Repo name stays kebab-case, job-or-object first, no `-app` suffix.
- **Job line:** benefit first. **Boundary line:** the honest limit. Both one line.
- **Status tag:** version + `maintained` / `experiment` / `frozen`, matching the status line in the tool's own README.
- **At creation, every new tool also gets:** job-first description, topics (`local-first`, `browser-tool`, `no-backend` + domain tags), homepage/demo link, README status + shelf lines, webidabi.com footer.
- **Cadence:** review cards when a version or status changes; a monthly workshop review keeps dates honest.
