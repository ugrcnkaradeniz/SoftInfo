const DAILY_TIP_CATEGORY_KEY = "softinfo:dailyTipCategory";
export const DAILY_TIP_CATEGORY_CHANGED_EVENT = "softinfo:dailyTipCategoryChanged";

export function getDailyTipCategory() {
  return localStorage.getItem(DAILY_TIP_CATEGORY_KEY) || "mixed";
}

export function setDailyTipCategory(value) {
  localStorage.setItem(DAILY_TIP_CATEGORY_KEY, value);
  window.dispatchEvent(new CustomEvent(DAILY_TIP_CATEGORY_CHANGED_EVENT, { detail: value }));
}
