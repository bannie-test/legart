"use client";
import Link from "next/link";
import { useState } from "react";
import { ArtThumb } from "./ArtThumb";

interface Props {
  href: string;
  thumb: string;
  title: string;
  thumbClassName: string;
  className?: string;
  unavailableLabel: string;
  unavailableHint: string;
  children?: React.ReactNode;
}

/** A painting card that turns into a non-clickable "coming soon" card when its picture is unavailable. */
export function LibraryCard({ href, thumb, title, thumbClassName, className = "", unavailableLabel, unavailableHint, children }: Props) {
  const [unavailable, setUnavailable] = useState(false);
  const body = (
    <>
      <ArtThumb
        src={thumb}
        alt={title}
        className={thumbClassName}
        fallbackLabel={unavailableLabel}
        fallbackHint={unavailableHint}
        onUnavailable={() => setUnavailable(true)}
      />
      {children}
    </>
  );
  if (unavailable) {
    return (
      <div className={`card overflow-hidden opacity-80 ${className}`} aria-disabled="true">
        {body}
      </div>
    );
  }
  return (
    <Link href={href} className={`card overflow-hidden transition-transform hover:-translate-y-0.5 ${className}`}>
      {body}
    </Link>
  );
}
