import { useCallback, useEffect, useState } from "react";
import type { PluginMeta, StoreIndex } from "../types/plugin";
import { loadIndex } from "../services/pluginLoader";

export type LoadState = "idle" | "loading" | "success" | "error";

export function usePlugins() {
  const [index, setIndex] = useState<StoreIndex | null>(null);
  const [plugins, setPlugins] = useState<PluginMeta[]>([]);
  const [state, setState] = useState<LoadState>("idle");
  const [error, setError] = useState<string>("");

  const reload = useCallback(async () => {
    setState("loading");
    setError("");
    try {
      const idx = await loadIndex();
      setIndex(idx);
      setPlugins(idx.plugins);
      setState("success");
    } catch (err) {
      console.error("[usePlugins] 数据源加载失败", err);
      setIndex(null);
      setPlugins([]);
      setState("error");
      setError("无法加载插件索引，请检查网络后重试。");
    }
  }, []);

  useEffect(() => {
    void reload();
  }, [reload]);

  return {
    index,
    plugins,
    state,
    error,
    reload,
  };
}
