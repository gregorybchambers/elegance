import type { Api } from "./api";
import { MemberService } from "./members";

const DAY_MS = 24 * 60 * 60 * 1000;

export async function renewalBanner(api: Api, memberId: string, now: Date, banner: HTMLElement) {
  const members = new MemberService(api);
  const member = await members.getMember(memberId);
  const visits = await members.getVisitsSince(memberId, new Date(now.getTime() - 90 * DAY_MS));

  const daysLeft = (member.expires.getTime() - now.getTime()) / DAY_MS;
  let percentOff = 0;
  if (daysLeft > 0 && daysLeft <= 30) {
    if (member.years >= 5) {
      percentOff = 20;
    } else if (visits.length === 0) {
      percentOff = 15;
    } else if (visits.length >= 12) {
      percentOff = 10;
    }
  }

  banner.hidden = percentOff === 0;
  if (percentOff > 0) {
    banner.textContent = `${member.name}, renew by ${member.expires.toLocaleDateString()} and save ${percentOff}%`;
    api.track("renewal_offer_shown", { memberId, percentOff });
  }
}

export async function openingHours(api: Api, line: HTMLElement) {
  const hours = await api.hoursToday();
  line.textContent = `Open today from ${hours.from} to ${hours.to}`;
}
