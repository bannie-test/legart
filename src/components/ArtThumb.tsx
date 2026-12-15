"use client";
import { useEffect, useRef, useState } from "react";

/** Friendly stand-in shown when a picture is missing, broken or has been taken down. */
export function ArtPlaceholder({ label, hint, className = "" }: { label: string; hint?: string; className?: string }) {
  return (
    <div
      role="img"
      aria-label={label}
      className={`flex flex-col items-center justify-center gap-1 p-3 text-center ${className}`}
      style={{ background: "repeating-linear-gradient(135deg, var(--surface-2) 0 12px, var(--sun-soft) 12px 24px)" }}
    >
      <span className="text-3xl" aria-hidden>🖼️</span>
      <span className="font-heading text-sm">{label}</span>
      {hint && <span className="text-xs muted">{hint}</span>}
    </div>
  );
}

interface Props {
  src: string;
  alt: string;
  className?: string;
  /** text of the placeholder when the image cannot be loaded */
  fallbackLabel: string;
  fallbackHint?: string;
  onUnavailable?: () => void;
}

export function ArtThumb({ src, alt, className = "", fallbackLabel, fallbackHint, onUnavailable }: Props) {
  const [failed, setFailed] = useState(false);
  const ref = useRef<HTMLImageElement>(null);
  const fail = () => {
    setFailed(true);
    onUnavailable?.();
  };
  // A server-rendered <img> can fail before React attaches onError, so check once after mounting.
  useEffect(() => {
    const img = ref.current;
    if (img && img.complete && img.naturalWidth === 0) fail();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [src]);
  if (failed) return <ArtPlaceholder label={fallbackLabel} hint={fallbackHint} className={className} />;
  return (
    <img
      ref={ref}
      src={src}
      alt={alt}
      loading="lazy"
      className={`object-cover ${className}`}
      onError={fail}
    />
  );
}
