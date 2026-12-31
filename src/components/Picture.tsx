'use client';

import React from 'react';

/**
 * Image responsive : AVIF et WebP en tailles multiples, puis repli sur l'original.
 *
 * Les variantes sont générées par scripts/optimize-images.py :
 *   /images/x.jpg -> /images/x-480.webp, x-800.webp, x-1200.webp et les .avif équivalents
 * Ce script écrit public/images/manifest.json avec, pour chaque original, les
 * tailles réellement présentes (une image de 600 px n'a que du 480). On ne
 * promet au navigateur que des fichiers qui existent.
 *
 * `sizes` est OBLIGATOIRE : sans lui le navigateur prend toujours la plus
 * grande variante et le gain disparaît.
 */
export interface PictureProps {
  src: string;
  alt: string;
  className?: string;
  /** Largeur d'affichage, ex. "(max-width: 768px) 100vw, 33vw" */
  sizes: string;
  /** Uniquement au-dessus de la ligne de flottaison (héro). */
  priority?: boolean;
}

import manifest from '../../public/images/manifest.json';

type Entry = { avif: number[]; webp: number[] };
const MANIFEST = (manifest as Record<string, Entry>) || {};
const OPTIMIZABLE = /^\/images\/.+\.(jpe?g|png)$/i;

export function variantSources(src: string): { base: string; avif: number[]; webp: number[] } {
  if (!OPTIMIZABLE.test(src || '')) return { base: '', avif: [], webp: [] };
  const e = MANIFEST[src];
  return { base: src.replace(/\.(jpe?g|png)$/i, ''), avif: e?.avif ?? [], webp: e?.webp ?? [] };
}

export function srcSet(base: string, ext: 'avif' | 'webp', widths: number[]): string {
  return widths.map((w) => `${base}-${w}.${ext} ${w}w`).join(', ');
}

export default function Picture({ src, alt, className, sizes, priority }: PictureProps) {
  const { base, avif, webp } = variantSources(src);
  const img = (
    <img
      src={src}
      alt={alt}
      className={className}
      sizes={sizes}
      loading={priority ? 'eager' : 'lazy'}
      fetchPriority={priority ? 'high' : undefined}
      decoding="async"
    />
  );
  if (!avif.length && !webp.length) return img;
  return (
    <picture>
      {avif.length > 0 && <source type="image/avif" srcSet={srcSet(base, 'avif', avif)} sizes={sizes} />}
      {webp.length > 0 && <source type="image/webp" srcSet={srcSet(base, 'webp', webp)} sizes={sizes} />}
      {img}
    </picture>
  );
}
