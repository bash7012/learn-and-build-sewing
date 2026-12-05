const STORAGE_KEY = 'stats-opt-out';

export function isOptedOut(): boolean {
  try {
    return localStorage.getItem(STORAGE_KEY) === '1';
  } catch {
    return false;
  }
}

/** Returns false when the browser refuses to store the choice. */
export function setOptedOut(optedOut: boolean): boolean {
  try {
    if (optedOut) localStorage.setItem(STORAGE_KEY, '1');
    else localStorage.removeItem(STORAGE_KEY);
    return true;
  } catch {
    return false;
  }
}
