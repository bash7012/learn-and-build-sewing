import type { CollectionEntry } from 'astro:content';

export const ISSUES_HREF = '/issues';

export type IssueEntry = CollectionEntry<'issues'>;
export type IssueKind = IssueEntry['data']['kind'];
export type IssueStatus = IssueEntry['data']['status'];

export const ISSUE_KIND_LABELS: Record<IssueKind, string> = {
  pattern: 'Pattern',
  fit: 'Fit',
  fabric: 'Fabric',
  construction: 'Construction',
  measurements: 'Measurements',
  drafting: 'Drafting',
  other: 'Other',
};

export type IssueFilter = {
  project?: string;
  kind?: string;
};

export function normalizePath(href: string): string {
  return href.replace(/\/$/, '') || '/';
}

export function isIssuesPath(currentPath: string): boolean {
  const path = normalizePath(currentPath);
  return path === ISSUES_HREF || path.startsWith(`${ISSUES_HREF}/`);
}

export function sortIssues(issues: IssueEntry[]): IssueEntry[] {
  return [...issues].sort((a, b) => {
    const dateDiff = b.data.date.getTime() - a.data.date.getTime();
    if (dateDiff !== 0) return dateDiff;
    return a.data.title.localeCompare(b.data.title);
  });
}

export function uniqueProjects(
  issues: IssueEntry[],
): { slug: string; label: string }[] {
  const seen = new Map<string, string>();
  for (const issue of issues) {
    if (!seen.has(issue.data.projectSlug)) {
      seen.set(issue.data.projectSlug, issue.data.project);
    }
  }
  return [...seen.entries()]
    .map(([slug, label]) => ({ slug, label }))
    .sort((a, b) => a.label.localeCompare(b.label));
}

export function uniqueKinds(issues: IssueEntry[]): IssueKind[] {
  const seen = new Set<IssueKind>();
  for (const issue of issues) seen.add(issue.data.kind);
  return [...seen].sort((a, b) =>
    ISSUE_KIND_LABELS[a].localeCompare(ISSUE_KIND_LABELS[b]),
  );
}

export function parseIssueFilter(filter?: string): IssueFilter {
  if (!filter) return {};
  const parts = filter.split('/').filter(Boolean);
  const result: IssueFilter = {};
  for (let index = 0; index < parts.length; index += 2) {
    const key = parts[index];
    const value = parts[index + 1];
    if (!value) continue;
    if (key === 'project') result.project = value;
    if (key === 'kind') result.kind = value;
  }
  return result;
}

export function issueFilterHref(filter: IssueFilter = {}): string {
  const parts: string[] = [];
  if (filter.project) parts.push('project', filter.project);
  if (filter.kind) parts.push('kind', filter.kind);
  return parts.length ? `${ISSUES_HREF}/${parts.join('/')}` : ISSUES_HREF;
}

export function issueFilterPaths(issues: IssueEntry[]): string[] {
  const projects = uniqueProjects(issues).map((project) => project.slug);
  const kinds = uniqueKinds(issues);
  const paths: string[] = [];

  for (const project of projects) {
    paths.push(`project/${project}`);
  }
  for (const kind of kinds) {
    paths.push(`kind/${kind}`);
  }
  for (const project of projects) {
    for (const kind of kinds) {
      paths.push(`project/${project}/kind/${kind}`);
    }
  }

  return paths;
}

export function filterIssues(
  issues: IssueEntry[],
  filter: IssueFilter,
): IssueEntry[] {
  return sortIssues(issues).filter((issue) => {
    if (filter.project && issue.data.projectSlug !== filter.project) {
      return false;
    }
    if (filter.kind && issue.data.kind !== filter.kind) {
      return false;
    }
    return true;
  });
}

export function issuesForHref(
  issues: IssueEntry[],
  href: string,
): IssueEntry[] {
  const path = normalizePath(href);
  return sortIssues(
    issues.filter((issue) => {
      const project = normalizePath(issue.data.projectHref);
      const step = issue.data.stepHref
        ? normalizePath(issue.data.stepHref)
        : null;
      return project === path || step === path;
    }),
  );
}
