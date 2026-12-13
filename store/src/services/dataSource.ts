const env = import.meta.env;

export const GITHUB_OWNER = env.VITE_GITHUB_OWNER || "AxT-Team";
export const GITHUB_REPO = env.VITE_GITHUB_REPO || "AxTBot-PluginStore";
export const GITHUB_BRANCH = env.VITE_GITHUB_BRANCH || "main";

const GITHUB_RAW_BASE = `https://raw.githubusercontent.com/${GITHUB_OWNER}/${GITHUB_REPO}/${GITHUB_BRANCH}`;

export function resolveIndexUrl(): string {
  if (env.VITE_ASSESS_BASE_URL) {
    return `${env.VITE_ASSESS_BASE_URL.replace(/\/+$/, "")}/index.json`;
  }
  return `${GITHUB_RAW_BASE}/index.json`;
}

export interface PluginSubmissionForm {
  name: string;
  pypi: string;
  owner: string;
  repo: string;
  category: string;
  tags: string;
  description: string;
}

export function buildEntryJson(form: PluginSubmissionForm): string {
  const repoUrl = `https://github.com/${form.owner.trim()}/${form.repo.trim()}`;
  const tags = form.tags
    .split(/[,，]/)
    .map((tag) => tag.trim())
    .filter(Boolean);
  return JSON.stringify(
    {
      name: form.name.trim(),
      version: "0.0.0",
      author: form.owner.trim(),
      description: form.description.trim(),
      pypi: form.pypi.trim(),
      pypi_url: `https://pypi.org/project/${form.pypi.trim()}/`,
      official: false,
      category: form.category.trim() || "其他",
      tags,
      homepage: repoUrl,
      repo: repoUrl,
      updated_at: new Date().toISOString().replace(/\.\d{3}Z$/, "Z"),
    },
    null,
    2,
  );
}

export function buildPrUrl(): string {
  return `https://github.com/${GITHUB_OWNER}/${GITHUB_REPO}/edit/${GITHUB_BRANCH}/index.json`;
}
