import type { Api, Member } from "./api";

export class MemberService {
  constructor(private api: Api) {}

  getMember(id: string): Promise<Member> {
    return this.api.member(id);
  }

  getVisitsSince(id: string, from: Date): Promise<Date[]> {
    return this.api.visitsSince(id, from);
  }
}
