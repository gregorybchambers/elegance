export interface Member {
  name: string;
  expires: Date;
  years: number;
}

export interface Api {
  member(id: string): Promise<Member>;
  visitsSince(id: string, from: Date): Promise<Date[]>;
  hoursToday(): Promise<{ from: string; to: string }>;
  track(event: string, details: Record<string, unknown>): void;
}
