import { getTranslations } from "next-intl/server";
import AnimatedLogo from "@/components/AnimatedLogo";

export default async function Loading() {
  const t = await getTranslations("loading");
  return (
    <div className="flex min-h-[60vh] items-center justify-center bg-[var(--bg)] px-4">
      <div className="flex flex-col items-center justify-center gap-4 text-center">
        <AnimatedLogo size={120} />
        <div className="space-y-1">
          <p className="font-heading text-2xl text-[var(--text)]">Legart</p>
          <p className="text-sm muted">{t("text")}</p>
        </div>
      </div>
    </div>
  );
}
