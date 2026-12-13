export interface PluginMeta {
  name: string;
  version: string;
  author: string;
  description: string;
  pypi: string;
  pypi_url?: string;
  official: boolean;
  category: string;
  tags: string[];
  homepage?: string;
  repo?: string;
  updated_at?: string;
}

export interface StoreIndex {
  count: number;
  updated_at: string;
  categories: string[];
  plugins: PluginMeta[];
}
