const LEARNED_ITEMS_KEY = "softinfo:learnedItems";
export const PROGRESS_CHANGED_EVENT = "softinfo:progressChanged";

function readLearnedItems() {
  try {
    const raw = localStorage.getItem(LEARNED_ITEMS_KEY);
    return raw ? new Set(JSON.parse(raw)) : new Set();
  } catch {
    return new Set();
  }
}

export function markLearned(key) {
  const items = readLearnedItems();
  if (items.has(key)) return;
  items.add(key);
  localStorage.setItem(LEARNED_ITEMS_KEY, JSON.stringify([...items]));
  window.dispatchEvent(new CustomEvent(PROGRESS_CHANGED_EVENT));
}

export function unmarkLearned(key) {
  const items = readLearnedItems();
  if (!items.has(key)) return;
  items.delete(key);
  localStorage.setItem(LEARNED_ITEMS_KEY, JSON.stringify([...items]));
  window.dispatchEvent(new CustomEvent(PROGRESS_CHANGED_EVENT));
}

export function isLearned(key) {
  return readLearnedItems().has(key);
}

export function getLearnedCount() {
  return readLearnedItems().size;
}
