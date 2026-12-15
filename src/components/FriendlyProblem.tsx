"use client";
import Link from "next/link";
import { useTranslations } from "next-intl";

export type ProblemCode = "missing-library-image" | "not-found" | "login-required" | "load-failed" | "no-config" | "no-source";

/** Plain-language explanation of why a picture or puzzle can't be shown, with a way forward. No technical details. */
export function FriendlyProblem({ code }: { code: ProblemCode | string }) {
  const t = useTranslations("problems");
  const known: ProblemCode[] = ["missing-library-image", "not-found", "login-required", "load-failed", "no-config", "no-source"];
  const c = (known as string[]).includes(code) ? (code as ProblemCode) : "load-failed";
  const icon = c === "login-required" ? "🔒" : c === "load-failed" ? "📶" : "🖼️";
  return (
    <div className="card mx-auto mt-10 max-w-md p-6 text-center">
      <div className="text-4xl" aria-hidden>{icon}</div>
      <h1 className="mt-2 text-xl">{t(`${c}.title`)}</h1>
      <p className="mt-1 muted">{t(`${c}.text`)}</p>
      <div className="mt-5 flex flex-wrap justify-center gap-2">
        {c === "login-required" && <Link href="/login" className="btn btn-primary">{t("actions.login")}</Link>}
        {c === "load-failed" && (
          <button className="btn btn-primary" onClick={() => window.location.reload()}>{t("actions.retry")}</button>
        )}
        <Link href="/library" className={`btn ${c === "login-required" || c === "load-failed" ? "" : "btn-primary"}`}>
          {t("actions.library")}
        </Link>
      </div>
    </div>
  );
}
