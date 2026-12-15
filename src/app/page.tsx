import Link from "next/link";
import { getLocale, getTranslations } from "next-intl/server";
import { ARTWORKS, libraryThumb } from "@/content/artworks";
import { LibraryCard } from "@/components/LibraryCard";
import { ContinueGame, JoinChallenge } from "@/components/HomeWidgets";
import { backendEnabled } from "@/lib/config";

export default async function Home() {
  const t = await getTranslations("home");
  const tl = await getTranslations("library");
  const locale = (await getLocale()) as "en" | "vi";
  const featured = ARTWORKS.slice(0, 6);

  return (
    <div className="space-y-8 py-4">
      <section
        className="studs-bg relative overflow-hidden border-2 border-[var(--ink)] p-6 text-[var(--text)] shadow-[var(--shadow-emph)] sm:p-10"
        style={{
          borderRadius: "255px 15px 225px 15px / 15px 225px 15px 255px",
        }}
      >
        <div
          className="relative z-10 max-w-xl rounded-[2rem] border-2 border-[var(--ink)] bg-white/75 p-5 backdrop-blur-[2px]"
          style={{
            borderRadius: "255px 25px 215px 25px / 15px 220px 15px 240px",
          }}
        >
          <div className="mb-3 inline-flex items-center gap-2 rounded-full border-2 border-[var(--ink)] bg-[var(--sun-soft)] px-3 py-1 text-xs font-bold uppercase tracking-[0.12em] text-[var(--text)]">
            {t("badge")}
          </div>
          <h1 className="text-3xl leading-tight text-[var(--text)] sm:text-5xl">
            {t("title")}
          </h1>
          <p className="mt-2 max-w-lg text-base text-[var(--muted)] sm:text-xl">
            {t("subtitle")}
          </p>
          <div className="mt-5 flex flex-wrap gap-3">
            <Link href="/library" className="btn btn-primary">
              {t("ctaLibrary")}
            </Link>
            <Link href="/upload" className="btn btn-sun">
              {t("ctaUpload")}
            </Link>
          </div>
        </div>
      </section>

      <ContinueGame />

      <section>
        <div className="mb-4 flex items-center justify-between gap-2">
          <h2 className="text-2xl text-[var(--text)]">{t("featured")}</h2>
          <Link
            href="/library"
            className="text-sm font-bold underline decoration-2 underline-offset-4"
          >
            {t("seeAll", { count: ARTWORKS.length })}
          </Link>
        </div>
        <div className="grid grid-cols-2 gap-4 sm:grid-cols-3">
          {featured.map((a, index) => (
            <LibraryCard
              key={a.id}
              href={`/setup?src=library:${a.id}`}
              thumb={libraryThumb(a.id)}
              title={a.title[locale]}
              thumbClassName="aspect-square w-full"
              className={index % 2 === 0 ? "-rotate-1" : "rotate-1"}
              unavailableLabel={tl("unavailable")}
              unavailableHint={tl("unavailableHint")}
            >
              <div className="border-t-2 border-[var(--ink)] bg-[var(--surface)] p-3 text-sm font-semibold text-[var(--text)]">
                {a.title[locale]}
              </div>
            </LibraryCard>
          ))}
        </div>
      </section>

      {backendEnabled() && <JoinChallenge />}

      <section className="grid gap-4 sm:grid-cols-3">
        {(["how1", "how2", "how3"] as const).map((k, i) => (
          <div
            key={k}
            className="card p-4"
            style={{
              transform:
                i === 1 ? "rotate(1deg)" : i === 2 ? "rotate(-1deg)" : "none",
            }}
          >
            <div className="mb-3 inline-flex h-10 w-10 items-center justify-center rounded-full border-2 border-[var(--ink)] bg-[var(--sun-soft)] text-xl font-bold text-[var(--text)]">
              {i + 1}
            </div>
            <p className="text-base leading-relaxed">{t(k)}</p>
          </div>
        ))}
      </section>
    </div>
  );
}
