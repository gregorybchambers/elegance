export interface Upload {
  file: File;
  isSending: boolean;
  isDone: boolean;
  hasFailed: boolean;
  url?: string;
  error?: string;
}

const MAX_BYTES = 10 * 1024 * 1024;

export function newUpload(file: File): Upload {
  if (file.size > MAX_BYTES) throw new Error("File is larger than 10 MB");
  return { file, isSending: false, isDone: false, hasFailed: false };
}

export async function send(upload: Upload, post: (file: File) => Promise<string>): Promise<Upload> {
  if (upload.file.size > MAX_BYTES) throw new Error("File is larger than 10 MB");
  try {
    const url = await post(upload.file);
    return { ...upload, isSending: false, isDone: true, url };
  } catch {
    return { ...upload, isSending: false };
  }
}

export function label(u: Upload): string {
  return ["Waiting", "Sending", "Done", "Failed"][+u.isSending | (+u.isDone << 1) | (+u.hasFailed * 3)];
}

export function link(u: Upload): string {
  if (u.isDone && u.url) return u.url;
  if (u.isDone && !u.url) throw new Error("done without url");
  return "";
}

export function bytesByType(uploads: Upload[]): Map<string, number> {
  const totals = new Map<string, number>();
  for (const { file } of uploads) {
    const soFar = totals.get(file.type) ?? 0;
    totals.set(file.type, soFar + file.size);
  }
  return totals;
}
