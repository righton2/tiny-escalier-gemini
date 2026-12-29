import { useEffect, useState, useMemo, useCallback, useRef } from 'react';
import {
  AlertTriangle,
  BookOpen,
  Box,
  ChevronLeft,
  ChevronRight,
  Download,
  FileText,
  Grid2x2,
  Maximize2,
  PanelLeftClose,
  PanelLeftOpen,
  Search,
  Square,
  X,
  ZoomIn,
  ZoomOut,
} from 'lucide-react';
import LivePlanView, { LivePlanData } from './components/LivePlanView';

interface PdfDoc {
  id: string;
  filename: string;
  url: string;
  sizeLabel: string;
  pageCount: number;
  pages: string[];
}

interface PageRef {
  docId: string;
  page: number;
  ref?: string;
}

interface ChapterEntry {
  ref: string;
  title: string;
  docId: string;
  docName: string;
  page: number;
  endPage: number;
  pageCount: number;
}

interface PieceEntry {
  id: string;
  grp: string;
  mat: string;
  desc: string;
  role: string;
  dims: string;
  x: string;
  y: string;
  z: string;
  tablePage: PageRef | null;
  planPages: PageRef[];
}

interface VigilanceEntry {
  code: string;
  titre: string;
  statut: string;
  texte: string;
  astRef: PageRef | null;
  ch7Page: PageRef | null;
}

interface SearchIndex {
  edition: string;
  version: number;
  totalPages: number;
  boxesTotal: number;
  boxesNoPlatines: number;
  chapters: ChapterEntry[];
  pieces: PieceEntry[];
  vigilances: VigilanceEntry[];
}

type ViewMode = 'page' | 'sheet' | 'pdf';
type SearchTab = 'all' | 'pieces' | 'chapters' | 'vigilances';

const DOC_META: Record<string, { title: string; subtitle: string }> = {
  A: { title: 'Plans et légendes', subtitle: 'Vues, support, éléments, plan de travail' },
  B: { title: 'Débit et achats', subtitle: 'Liste des éléments, débit, calepinage' },
  C: { title: 'Fabrication et pose', subtitle: 'Fixations, coupes, guide pas à pas' },
  D: { title: 'Suivi', subtitle: 'Meuble cuisine, vigilances V1–V26' },
};

function norm(s: string): string {
  return s
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '');
}

function statusBadgeClass(statut: string): string {
  const s = norm(statut);
  if (s.includes('regl') || s.includes('valid')) {
    return 'bg-emerald-100 text-emerald-800 border-emerald-300';
  }
  if (s.includes('ouvert')) {
    return 'bg-amber-100 text-amber-900 border-amber-300';
  }
  return 'bg-stone-200 text-stone-800 border-stone-300';
}

const LIVE_CHAPTER_MAP: Record<string, { ref: string; title: string }> = {
  'A:3': { ref: 'A:1.2', title: 'Perspective depuis le sud-est' },
  'A:4': { ref: 'A:1.3', title: 'Perspective depuis le nord-est' },
  'A:5': { ref: 'A:1.4', title: 'Vue SUD' },
  'A:6': { ref: 'A:1.5', title: 'Vue EST' },
  'A:7': { ref: 'A:1.6', title: 'Vue NORD' },
  'C:8': { ref: 'C:1.7', title: 'Garde-corps et ancrages (V15)' },
};

export default function App() {
  const [docs, setDocs] = useState<PdfDoc[]>([]);
  const [searchIndex, setSearchIndex] = useState<SearchIndex | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const [activeDocId, setActiveDocId] = useState<string>('A');
  const [pageIndex, setPageIndex] = useState<number>(0);
  const [viewMode, setViewMode] = useState<ViewMode>('page');
  const [zoom, setZoom] = useState<number>(100);
  const [fitWidth, setFitWidth] = useState<boolean>(true);
  const [sidebarOpen, setSidebarOpen] = useState<boolean>(true);

  const [searchOpen, setSearchOpen] = useState<boolean>(false);
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [searchTab, setSearchTab] = useState<SearchTab>('all');
  const [selectedPieceId, setSelectedPieceId] = useState<string | null>(null);
  const [liveData, setLiveData] = useState<LivePlanData | null>(null);
  const [useLiveView, setUseLiveView] = useState<boolean>(true);
  const searchInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    Promise.all([
      fetch('/pdf-manifest.json').then((res) => {
        if (!res.ok) throw new Error('Manifeste PDF introuvable');
        return res.json() as Promise<PdfDoc[]>;
      }),
      fetch('/search-index.json')
        .then((res) => (res.ok ? (res.json() as Promise<SearchIndex>) : null))
        .catch(() => null),
      fetch('/live-plan-data.json')
        .then((res) => (res.ok ? (res.json() as Promise<LivePlanData>) : null))
        .catch(() => null),
    ])
      .then(([manifest, index, live]) => {
        setDocs(manifest);
        setSearchIndex(index);
        setLiveData(live);
        if (manifest.length > 0) setActiveDocId(manifest[0].id);
        setLoading(false);
      })
      .catch((err) => {
        setError(err instanceof Error ? err.message : 'Erreur de chargement');
        setLoading(false);
      });
  }, []);

  const activeDoc = useMemo(
    () => docs.find((d) => d.id === activeDocId) ?? docs[0] ?? null,
    [docs, activeDocId]
  );

  const totalPagesAll = useMemo(
    () => docs.reduce((sum, d) => sum + d.pageCount, 0),
    [docs]
  );

  const currentChapter = useMemo(() => {
    if (!searchIndex || !activeDoc) return null;
    const pNum = pageIndex + 1;
    return (
      searchIndex.chapters.find(
        (c) => c.docId === activeDoc.id && pNum >= c.page && pNum <= c.endPage
      ) ?? null
    );
  }, [searchIndex, activeDoc, pageIndex]);

  const livePageInfo = useMemo(() => {
    if (!activeDoc || !liveData) return null;
    const key = `${activeDoc.id}:${pageIndex + 1}`;
    const mapped = LIVE_CHAPTER_MAP[key];
    if (mapped) return mapped;
    if (currentChapter && ['A:1.2', 'A:1.3', 'A:1.4', 'A:1.5', 'A:1.6', 'C:1.7'].includes(currentChapter.ref)) {
      return { ref: currentChapter.ref, title: currentChapter.title };
    }
    return null;
  }, [activeDoc, pageIndex, liveData, currentChapter]);

  const selectDoc = useCallback((id: string) => {
    setActiveDocId(id);
    setPageIndex(0);
  }, []);

  const jumpTo = useCallback(
    (docId: string, page: number) => {
      const target = docs.find((d) => d.id === docId);
      if (!target) return;
      setActiveDocId(docId);
      setPageIndex(Math.min(target.pageCount - 1, Math.max(0, page - 1)));
      if (viewMode === 'pdf') setViewMode('page');
    },
    [docs, viewMode]
  );

  const goPrev = useCallback(() => {
    if (!activeDoc) return;
    if (viewMode === 'sheet') {
      setPageIndex((i) => Math.max(0, Math.floor(i / 4) * 4 - 4));
    } else {
      setPageIndex((i) => Math.max(0, i - 1));
    }
  }, [activeDoc, viewMode]);

  const goNext = useCallback(() => {
    if (!activeDoc) return;
    if (viewMode === 'sheet') {
      setPageIndex((i) => {
        const next = Math.floor(i / 4) * 4 + 4;
        return next < activeDoc.pageCount ? next : i;
      });
    } else {
      setPageIndex((i) => Math.min(activeDoc.pageCount - 1, i + 1));
    }
  }, [activeDoc, viewMode]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setSearchOpen(true);
        requestAnimationFrame(() => searchInputRef.current?.focus());
        return;
      }
      if (e.key === 'Escape' && searchOpen) {
        setSearchOpen(false);
        return;
      }
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) return;
      if (e.key === '/') {
        e.preventDefault();
        setSearchOpen(true);
        requestAnimationFrame(() => searchInputRef.current?.focus());
        return;
      }
      if (viewMode === 'pdf') return;
      if (e.key === 'ArrowLeft') goPrev();
      else if (e.key === 'ArrowRight') goNext();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [goPrev, goNext, viewMode, searchOpen]);

  const toggleSearch = () => {
    setSearchOpen((prev) => {
      const next = !prev;
      if (next) requestAnimationFrame(() => searchInputRef.current?.focus());
      return next;
    });
  };

  const filtered = useMemo(() => {
    if (!searchIndex) return { chapters: [], pieces: [], vigilances: [] };
    const q = norm(searchQuery.trim());
    const chapters = q
      ? searchIndex.chapters.filter((c) =>
          norm(`${c.ref} ${c.title} ${c.docId} ${c.docName}`).includes(q)
        )
      : searchIndex.chapters.filter((c) => !['0c', '0s', '0l'].includes(c.ref));
    const pieces = q
      ? searchIndex.pieces
          .filter((p) =>
            norm(`${p.id} ${p.desc} ${p.mat} ${p.role} ${p.grp}`).includes(q)
          )
          .sort((a, b) => {
            const ae = norm(a.id) === q ? 0 : norm(a.id).startsWith(q) ? 1 : 2;
            const be = norm(b.id) === q ? 0 : norm(b.id).startsWith(q) ? 1 : 2;
            return ae - be || a.id.localeCompare(b.id);
          })
      : searchIndex.pieces;
    const vigilances = q
      ? searchIndex.vigilances.filter((v) =>
          norm(`${v.code} ${v.titre} ${v.statut} ${v.texte}`).includes(q)
        )
      : searchIndex.vigilances;
    return { chapters, pieces, vigilances };
  }, [searchIndex, searchQuery]);

  const sheetStart = Math.floor(pageIndex / 4) * 4;
  const sheetPages = activeDoc
    ? activeDoc.pages.slice(sheetStart, sheetStart + 4).map((src, idx) => ({
        src,
        index: sheetStart + idx,
      }))
    : [];

  const handleZoomOut = () => {
    setFitWidth(false);
    setZoom((z) => Math.max(40, z - 20));
  };

  const handleZoomIn = () => {
    setFitWidth(false);
    setZoom((z) => Math.min(240, z + 20));
  };

  const handleFit = () => {
    setFitWidth(true);
    setZoom(100);
  };

  if (loading) {
    return (
      <div className="flex h-full items-center justify-center bg-[#efeee9] text-[#333]">
        <div className="text-sm font-medium tracking-wide">Chargement des plans PDF…</div>
      </div>
    );
  }

  if (error || !activeDoc) {
    return (
      <div className="flex h-full items-center justify-center bg-[#efeee9] text-[#9b2c2c]">
        <div className="rounded border border-[#c0504d]/30 bg-white px-6 py-4 text-sm shadow-sm">
          {error ?? 'Aucun document PDF généré.'}
        </div>
      </div>
    );
  }

  const versionMatch = activeDoc.filename.match(/v(\d+(?:\.\d+)?)\.pdf$/i);
  const versionLabel = versionMatch ? `v${versionMatch[1]}` : '';

  const showChapters = searchTab === 'all' || searchTab === 'chapters';
  const showPieces = searchTab === 'all' || searchTab === 'pieces';
  const showVigilances = searchTab === 'all' || searchTab === 'vigilances';

  const maxAll = 12;
  const displayedChapters = searchTab === 'all' && !searchQuery ? filtered.chapters.slice(0, 8) : filtered.chapters.slice(0, 40);
  const displayedPieces = searchTab === 'all' ? filtered.pieces.slice(0, searchQuery ? maxAll : 10) : filtered.pieces;
  const displayedVigilances = searchTab === 'all' ? filtered.vigilances.slice(0, searchQuery ? maxAll : 8) : filtered.vigilances;

  return (
    <div className="flex h-full flex-col overflow-hidden bg-[#efeee9]">
      {/* Architectural Black + Gold Header */}
      <header className="shrink-0 bg-[#111110] text-white">
        <div className="flex flex-wrap items-center justify-between gap-3 px-4 py-2.5">
          <div className="flex items-center gap-3 min-w-0">
            <button
              type="button"
              onClick={() => setSidebarOpen((o) => !o)}
              className="rounded p-1.5 text-neutral-300 transition hover:bg-white/10 hover:text-white cursor-pointer"
              title={sidebarOpen ? 'Masquer les miniatures' : 'Afficher les miniatures'}
            >
              {sidebarOpen ? <PanelLeftClose className="h-4 w-4" /> : <PanelLeftOpen className="h-4 w-4" />}
            </button>
            <div className="min-w-0">
              <div className="flex items-baseline gap-2">
                <h1 className="truncate text-sm font-bold tracking-wider uppercase">
                  Escalier Tiny — Plan A850
                </h1>
                {versionLabel && (
                  <span className="text-[11px] font-medium text-[#d9c98f]">
                    {versionLabel} · {totalPagesAll} p.
                  </span>
                )}
              </div>
              <p className="truncate text-[11px] text-neutral-400">
                {activeDoc.id} — {DOC_META[activeDoc.id]?.title ?? activeDoc.filename} ({activeDoc.pageCount} pages, {activeDoc.sizeLabel})
              </p>
            </div>
          </div>

          {/* Document Selector Tabs */}
          <nav className="flex items-center gap-1 overflow-x-auto" aria-label="Documents PDF">
            {docs.map((doc) => {
              const active = doc.id === activeDoc.id;
              return (
                <button
                  key={doc.id}
                  type="button"
                  onClick={() => selectDoc(doc.id)}
                  className={`flex items-center gap-1.5 rounded px-2.5 py-1.5 text-xs font-medium whitespace-nowrap transition cursor-pointer ${
                    active
                      ? 'bg-[#b8964a] text-[#111110] font-semibold'
                      : 'bg-white/10 text-neutral-200 hover:bg-white/20'
                  }`}
                >
                  <span className="font-bold">{doc.id}</span>
                  <span className="hidden sm:inline">{DOC_META[doc.id]?.title}</span>
                  <span className={`text-[10px] ${active ? 'text-[#111110]/75' : 'text-neutral-400'}`}>
                    {doc.pageCount}p
                  </span>
                </button>
              );
            })}
          </nav>

          {/* Actions: Search + Download */}
          <div className="flex shrink-0 items-center gap-2">
            {searchIndex && (
              <button
                type="button"
                onClick={toggleSearch}
                className={`flex items-center gap-1.5 rounded border px-2.5 py-1.5 text-xs font-semibold transition cursor-pointer ${
                  searchOpen
                    ? 'border-[#b8964a] bg-[#b8964a] text-[#111110]'
                    : 'border-white/20 bg-white/10 text-neutral-100 hover:bg-white/20'
                }`}
                title="Recherche rapide ( / ou Ctrl+K )"
              >
                <Search className="h-3.5 w-3.5" />
                <span className="hidden sm:inline">Recherche</span>
              </button>
            )}
            <a
              href="/DECISIONS_VISUELLES_EN_SUSPENS_v15.16.txt"
              download="DECISIONS_VISUELLES_EN_SUSPENS_v15.16.txt"
              className="flex items-center gap-1.5 rounded border border-[#b8964a]/60 bg-[#b8964a]/20 px-2.5 py-1.5 text-xs font-semibold text-[#f5e6bb] transition hover:bg-[#b8964a] hover:text-[#111110]"
              title="Télécharger la liste complète des points à trancher et éléments non dessinés (TXT)"
            >
              <Download className="h-3.5 w-3.5 shrink-0" />
              <span className="sm:hidden">TXT</span>
              <span className="hidden sm:inline">À trancher TXT</span>
            </a>
            <a
              href="/AUDIT_SUIVI_v15.16.csv"
              download="AUDIT_SUIVI_v15.16.csv"
              className="flex items-center gap-1.5 rounded border border-[#b8964a]/60 bg-[#b8964a]/20 px-2.5 py-1.5 text-xs font-semibold text-[#f5e6bb] transition hover:bg-[#b8964a] hover:text-[#111110]"
              title="Télécharger le tableau d'audit v15.16 (CSV)"
            >
              <Download className="h-3.5 w-3.5 shrink-0" />
              <span className="sm:hidden">CSV</span>
              <span className="hidden sm:inline">Audit CSV</span>
            </a>
            <a
              href={encodeURI(activeDoc.url)}
              download={activeDoc.filename}
              className="flex items-center gap-1.5 rounded border border-[#b8964a]/60 bg-[#b8964a]/15 px-3 py-1.5 text-xs font-semibold text-[#f0dfad] transition hover:bg-[#b8964a] hover:text-[#111110]"
            >
              <Download className="h-3.5 w-3.5" />
              <span>PDF {activeDoc.id}</span>
            </a>
          </div>
        </div>
        {/* Signature Gold Rule */}
        <div className="h-[2.5px] w-full bg-[#b8964a]" />
      </header>

      {/* Secondary Toolbar */}
      <div className="flex shrink-0 flex-wrap items-center justify-between gap-2 border-b border-[#d4d2c9] bg-[#f8f7f3] px-4 py-1.5 text-xs">
        {/* Navigation */}
        <div className="flex items-center gap-1.5 min-w-0">
          <button
            type="button"
            onClick={goPrev}
            disabled={viewMode === 'pdf' || (viewMode === 'sheet' ? sheetStart === 0 : pageIndex === 0)}
            className="rounded border border-[#d4d2c9] bg-white p-1 text-[#222] transition hover:bg-[#efefec] disabled:opacity-35 cursor-pointer disabled:cursor-default"
            title="Page précédente (←)"
          >
            <ChevronLeft className="h-4 w-4" />
          </button>
          <div className="flex items-center gap-1 px-1">
            {viewMode === 'sheet' ? (
              <span className="font-semibold tabular-nums text-[#222]">
                Pages {sheetStart + 1}–{Math.min(sheetStart + 4, activeDoc.pageCount)} / {activeDoc.pageCount}
              </span>
            ) : (
              <>
                <span className="text-[#666]">Page</span>
                <input
                  type="number"
                  min={1}
                  max={activeDoc.pageCount}
                  value={pageIndex + 1}
                  onChange={(e) => {
                    const v = parseInt(e.target.value, 10);
                    if (!Number.isNaN(v)) {
                      setPageIndex(Math.min(activeDoc.pageCount - 1, Math.max(0, v - 1)));
                    }
                  }}
                  className="w-12 rounded border border-[#d4d2c9] bg-white px-1.5 py-0.5 text-center font-semibold tabular-nums text-[#222] focus:border-[#b8964a] focus:outline-none"
                />
                <span className="tabular-nums text-[#666]">/ {activeDoc.pageCount}</span>
              </>
            )}
          </div>
          <button
            type="button"
            onClick={goNext}
            disabled={
              viewMode === 'pdf' ||
              (viewMode === 'sheet'
                ? sheetStart + 4 >= activeDoc.pageCount
                : pageIndex >= activeDoc.pageCount - 1)
            }
            className="rounded border border-[#d4d2c9] bg-white p-1 text-[#222] transition hover:bg-[#efefec] disabled:opacity-35 cursor-pointer disabled:cursor-default"
            title="Page suivante (→)"
          >
            <ChevronRight className="h-4 w-4" />
          </button>
          {currentChapter && viewMode !== 'pdf' && (
            <span className="ml-2 hidden truncate rounded border border-[#d4d2c9] bg-white px-2 py-0.5 text-[11px] font-medium text-[#444] lg:inline">
              {currentChapter.ref} — {currentChapter.title}
            </span>
          )}
        </div>

        {/* View Mode Switch */}
        <div className="flex items-center gap-0.5 rounded border border-[#d4d2c9] bg-white p-0.5">
          <button
            type="button"
            onClick={() => setViewMode('page')}
            className={`flex items-center gap-1 rounded px-2 py-1 font-medium transition cursor-pointer ${
              viewMode === 'page' ? 'bg-[#1a1a18] text-white' : 'text-[#444] hover:bg-[#efefec]'
            }`}
          >
            <Square className="h-3 w-3" />
            <span>Page</span>
          </button>
          <button
            type="button"
            onClick={() => setViewMode('sheet')}
            className={`flex items-center gap-1 rounded px-2 py-1 font-medium transition cursor-pointer ${
              viewMode === 'sheet' ? 'bg-[#1a1a18] text-white' : 'text-[#444] hover:bg-[#efefec]'
            }`}
          >
            <Grid2x2 className="h-3 w-3" />
            <span>Planche 4</span>
          </button>
          <button
            type="button"
            onClick={() => setViewMode('pdf')}
            className={`flex items-center gap-1 rounded px-2 py-1 font-medium transition cursor-pointer ${
              viewMode === 'pdf' ? 'bg-[#1a1a18] text-white' : 'text-[#444] hover:bg-[#efefec]'
            }`}
          >
            <FileText className="h-3 w-3" />
            <span>PDF natif</span>
          </button>
        </div>

        {/* Zoom Controls */}
        <div className={`flex items-center gap-1 ${viewMode !== 'page' ? 'invisible pointer-events-none' : ''}`}>
          <button
            type="button"
            onClick={handleZoomOut}
            className="rounded border border-[#d4d2c9] bg-white p-1 text-[#222] transition hover:bg-[#efefec] cursor-pointer"
            title="Zoom arrière"
          >
            <ZoomOut className="h-3.5 w-3.5" />
          </button>
          <span className="w-12 text-center font-semibold tabular-nums text-[#333]">
            {fitWidth ? 'Ajust.' : `${zoom}%`}
          </span>
          <button
            type="button"
            onClick={handleZoomIn}
            className="rounded border border-[#d4d2c9] bg-white p-1 text-[#222] transition hover:bg-[#efefec] cursor-pointer"
            title="Zoom avant"
          >
            <ZoomIn className="h-3.5 w-3.5" />
          </button>
          <button
            type="button"
            onClick={handleFit}
            className={`ml-1 flex items-center gap-1 rounded border px-2 py-1 font-medium transition cursor-pointer ${
              fitWidth
                ? 'border-[#b8964a] bg-[#b8964a]/15 text-[#111110]'
                : 'border-[#d4d2c9] bg-white text-[#444] hover:bg-[#efefec]'
            }`}
            title="Ajuster à la fenêtre"
          >
            <Maximize2 className="h-3 w-3" />
            <span className="hidden md:inline">Ajuster</span>
          </button>
        </div>
      </div>

      {/* Main Content Area */}
      <div className="flex flex-1 min-h-0 overflow-hidden">
        {/* Thumbnail Sidebar */}
        {sidebarOpen && viewMode !== 'pdf' && (
          <aside className="w-40 shrink-0 overflow-y-auto border-r border-[#d4d2c9] bg-[#e6e4dd] p-2.5 sm:w-44">
            <div className="mb-2 px-1 text-[10px] font-bold tracking-wider uppercase text-[#555]">
              Doc {activeDoc.id} · {activeDoc.pageCount} pages
            </div>
            <div className="flex flex-col gap-2.5">
              {activeDoc.pages.map((src, idx) => {
                const isSelected =
                  viewMode === 'sheet'
                    ? idx >= sheetStart && idx < sheetStart + 4
                    : idx === pageIndex;
                return (
                  <button
                    key={src}
                    type="button"
                    onClick={() => setPageIndex(idx)}
                    className={`group flex flex-col items-center rounded p-1 transition cursor-pointer ${
                      isSelected
                        ? 'bg-[#b8964a]/25 ring-2 ring-[#b8964a]'
                        : 'hover:bg-black/5'
                    }`}
                  >
                    <div className="w-full overflow-hidden rounded-[2px] border border-[#bdbab0] bg-white shadow-xs">
                      <img
                        src={src}
                        alt={`Page ${idx + 1}`}
                        loading="lazy"
                        className="block w-full h-auto"
                      />
                    </div>
                    <span
                      className={`mt-1 text-[10px] font-semibold tabular-nums ${
                        isSelected ? 'text-[#111]' : 'text-[#555]'
                      }`}
                    >
                      p. {idx + 1}
                    </span>
                  </button>
                );
              })}
            </div>
          </aside>
        )}

        {/* Viewer Stage */}
        <main className="flex-1 overflow-auto bg-[#d8d6ce] p-3 sm:p-5">
          {viewMode === 'pdf' ? (
            <div className="h-full w-full overflow-hidden rounded border border-[#b5b2a8] bg-white shadow-md">
              <iframe
                key={activeDoc.url}
                src={encodeURI(activeDoc.url)}
                title={activeDoc.filename}
                className="h-full w-full border-0"
              />
            </div>
          ) : viewMode === 'sheet' ? (
            <div className="mx-auto grid max-w-6xl grid-cols-1 gap-4 md:grid-cols-2">
              {sheetPages.map(({ src, index }) => (
                <button
                  key={src}
                  type="button"
                  onClick={() => {
                    setPageIndex(index);
                    setViewMode('page');
                  }}
                  className="group relative overflow-hidden rounded border border-[#b5b2a8] bg-white shadow-md transition hover:border-[#b8964a] hover:shadow-lg cursor-pointer"
                >
                  <img
                    src={src}
                    alt={`${activeDoc.id} page ${index + 1}`}
                    className="block w-full h-auto"
                  />
                  <span className="absolute bottom-2 right-2 rounded bg-[#111]/80 px-2 py-0.5 text-[10px] font-semibold text-white opacity-80 transition group-hover:opacity-100">
                    {activeDoc.id} p.{index + 1}
                  </span>
                </button>
              ))}
            </div>
          ) : (
            <div className="flex min-h-full flex-col items-center justify-start gap-2.5">
              {livePageInfo && (
                <div
                  className="flex w-full flex-wrap items-center justify-between gap-2 rounded border border-[#c9c6bc] bg-[#f8f7f3] px-3 py-1.5 text-xs shadow-xs"
                  style={
                    fitWidth
                      ? { maxWidth: '1169px' }
                      : { width: `${Math.round(11.69 * zoom)}px`, maxWidth: 'none' }
                  }
                >
                  <div className="flex flex-wrap items-center gap-1.5">
                    <div className="flex items-center gap-0.5 rounded border border-[#d4d2c9] bg-white p-0.5">
                      <button
                        type="button"
                        onClick={() => setUseLiveView(true)}
                        className={`rounded px-2 py-1 text-[11px] font-semibold transition cursor-pointer ${
                          useLiveView
                            ? 'bg-[#1a1a18] text-[#f0dfad]'
                            : 'text-[#444] hover:bg-[#efefec]'
                        }`}
                      >
                        Vue à jour (cordes tissées)
                      </button>
                      <button
                        type="button"
                        onClick={() => setUseLiveView(false)}
                        className={`rounded px-2 py-1 text-[11px] font-semibold transition cursor-pointer ${
                          !useLiveView
                            ? 'bg-[#1a1a18] text-white'
                            : 'text-[#444] hover:bg-[#efefec]'
                        }`}
                      >
                        PDF statique
                      </button>
                    </div>

                    {useLiveView && liveData && (
                      <span className="rounded border border-[#2a6f97]/40 bg-[#2a6f97]/10 px-2 py-1 text-[11px] font-semibold text-[#1b4f62]">
                        Option B M4+M5 validée · {liveData.gardeCorps.brins} brins · {liveData.gardeCorps.pitons} pitons
                      </span>
                    )}
                  </div>

                  <div className="flex items-center gap-2 text-[11px]">
                    {livePageInfo.ref !== 'C:1.7' ? (
                      <button
                        type="button"
                        onClick={() => jumpTo('C', 8)}
                        className="rounded border border-[#b8964a] bg-[#b8964a]/15 px-2 py-1 font-semibold text-[#5c4814] transition hover:bg-[#b8964a] hover:text-[#111] cursor-pointer"
                      >
                        Détail C:1.7
                      </button>
                    ) : (
                      <button
                        type="button"
                        onClick={() => jumpTo('A', 3)}
                        className="rounded border border-[#b8964a] bg-[#b8964a]/15 px-2 py-1 font-semibold text-[#5c4814] transition hover:bg-[#b8964a] hover:text-[#111] cursor-pointer"
                      >
                        Perspective A:1.2
                      </button>
                    )}
                  </div>
                </div>
              )}

              <div
                style={
                  fitWidth
                    ? { width: '100%', maxWidth: '1169px' }
                    : { width: `${Math.round(11.69 * zoom)}px`, maxWidth: 'none' }
                }
              >
                {livePageInfo && useLiveView && liveData ? (
                  <LivePlanView
                    chapterRef={livePageInfo.ref}
                    chapterTitle={livePageInfo.title}
                    docId={activeDoc.id}
                    pageNumber={pageIndex + 1}
                    pageCount={activeDoc.pageCount}
                    data={liveData}
                  />
                ) : (
                  <div className="overflow-hidden rounded-[2px] border border-[#b5b2a8] bg-white shadow-lg">
                    <img
                      src={activeDoc.pages[pageIndex]}
                      alt={`${activeDoc.filename} — page ${pageIndex + 1}`}
                      className="block w-full h-auto select-none"
                    />
                  </div>
                )}
              </div>
            </div>
          )}
        </main>

        {/* Practical Quick-Search & Jump Panel */}
        {searchOpen && searchIndex && (
          <aside className="flex w-80 shrink-0 flex-col border-l border-[#d4d2c9] bg-[#f8f7f3] shadow-lg sm:w-88">
            <div className="shrink-0 border-b border-[#d4d2c9] p-3">
              <div className="mb-2 flex items-center justify-between">
                <span className="text-[11px] font-bold tracking-wider uppercase text-[#111]">
                  Accès rapide
                </span>
                <button
                  type="button"
                  onClick={() => setSearchOpen(false)}
                  className="rounded p-1 text-[#555] hover:bg-[#e6e4dd] hover:text-[#111] cursor-pointer"
                  title="Fermer (Échap)"
                >
                  <X className="h-3.5 w-3.5" />
                </button>
              </div>
              <div className="relative">
                <Search className="pointer-events-none absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-[#777]" />
                <input
                  ref={searchInputRef}
                  type="text"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  placeholder="Pièce (M5, TQ1), chap. (A:3.2), V12…"
                  className="w-full rounded border border-[#c9c6bc] bg-white py-1.5 pl-8 pr-7 text-xs text-[#111] placeholder:text-[#888] focus:border-[#b8964a] focus:outline-none"
                />
                {searchQuery && (
                  <button
                    type="button"
                    onClick={() => setSearchQuery('')}
                    className="absolute right-2 top-1/2 -translate-y-1/2 text-[#888] hover:text-[#222] cursor-pointer"
                    title="Effacer"
                  >
                    <X className="h-3.5 w-3.5" />
                  </button>
                )}
              </div>

              <div className="mt-2 grid grid-cols-4 gap-1 text-[11px]">
                {(
                  [
                    ['all', 'Tout'],
                    ['pieces', `Pièces`],
                    ['chapters', 'Chap.'],
                    ['vigilances', 'V1–26'],
                  ] as [SearchTab, string][]
                ).map(([tab, label]) => (
                  <button
                    key={tab}
                    type="button"
                    onClick={() => setSearchTab(tab)}
                    className={`rounded border px-1.5 py-1 font-medium transition cursor-pointer ${
                      searchTab === tab
                        ? 'border-[#111110] bg-[#111110] text-[#f0dfad]'
                        : 'border-[#d4d2c9] bg-white text-[#444] hover:bg-[#efefec]'
                    }`}
                  >
                    {label}
                  </button>
                ))}
              </div>
              <div className="mt-2 text-[10px] text-[#666]">
                {searchIndex.boxesTotal} boîtes ({searchIndex.boxesNoPlatines} sans platines) · {searchIndex.totalPages} p. · raccourci <span className="font-mono font-semibold text-[#333]">/</span>
              </div>
            </div>

            <div className="flex-1 overflow-y-auto p-2.5 space-y-4">
              {showPieces && filtered.pieces.length > 0 && (
                <section>
                  <div className="mb-1.5 flex items-center gap-1.5 px-1 text-[10px] font-bold tracking-wider uppercase text-[#555]">
                    <Box className="h-3 w-3 text-[#b8964a]" />
                    <span>Pièces ({filtered.pieces.length})</span>
                  </div>
                  <div className="space-y-1.5">
                    {displayedPieces.map((p) => {
                      const expanded = selectedPieceId === p.id || (searchQuery.trim().length > 0 && filtered.pieces.length <= 3);
                      return (
                        <div
                          key={p.id}
                          className="rounded border border-[#dcd9cf] bg-white p-2 text-xs transition hover:border-[#b8964a]"
                        >
                          <button
                            type="button"
                            onClick={() => setSelectedPieceId(expanded ? null : p.id)}
                            className="flex w-full items-start justify-between gap-2 text-left cursor-pointer"
                          >
                            <div className="min-w-0">
                              <div className="flex items-center gap-1.5">
                                <span className="font-bold text-[#111]">{p.id}</span>
                                <span className="truncate text-[10px] text-[#666]">{p.mat}</span>
                              </div>
                              <div className="truncate text-[11px] text-[#444]">{p.desc}</div>
                            </div>
                            <span className="shrink-0 text-[10px] font-medium tabular-nums text-[#666]">
                              {p.dims.replace(' mm', '')}
                            </span>
                          </button>

                          {expanded && (
                            <div className="mt-2 border-t border-[#eceae2] pt-2 text-[11px] text-[#444]">
                              <div className="font-mono text-[10px] text-[#555]">
                                X {p.x} · Y {p.y} · Z {p.z} mm
                              </div>
                              {p.role && <div className="mt-1 text-[10px] text-[#666]">{p.role}</div>}
                            </div>
                          )}

                          <div className="mt-1.5 flex flex-wrap gap-1">
                            {p.tablePage && (
                              <button
                                type="button"
                                onClick={() => jumpTo(p.tablePage!.docId, p.tablePage!.page)}
                                className="rounded border border-[#b8964a]/60 bg-[#b8964a]/15 px-1.5 py-0.5 text-[10px] font-semibold text-[#5c4814] hover:bg-[#b8964a] hover:text-[#111] cursor-pointer"
                              >
                                Tab {p.tablePage.ref ?? p.tablePage.docId} p.{p.tablePage.page}
                              </button>
                            )}
                            {p.planPages.slice(0, expanded ? 8 : 3).map((pl) => (
                              <button
                                key={`${pl.docId}-${pl.page}`}
                                type="button"
                                onClick={() => jumpTo(pl.docId, pl.page)}
                                className="rounded border border-[#d4d2c9] bg-[#f8f7f3] px-1.5 py-0.5 text-[10px] font-medium text-[#333] hover:border-[#111] hover:bg-[#111] hover:text-white cursor-pointer"
                              >
                                {pl.ref ? `${pl.ref} (p.${pl.page})` : `${pl.docId} p.${pl.page}`}
                              </button>
                            ))}
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </section>
              )}

              {showChapters && filtered.chapters.length > 0 && (
                <section>
                  <div className="mb-1.5 flex items-center gap-1.5 px-1 text-[10px] font-bold tracking-wider uppercase text-[#555]">
                    <BookOpen className="h-3 w-3 text-[#b8964a]" />
                    <span>Chapitres ({filtered.chapters.length})</span>
                  </div>
                  <div className="space-y-1">
                    {displayedChapters.map((c) => {
                      const active = activeDoc.id === c.docId && pageIndex + 1 >= c.page && pageIndex + 1 <= c.endPage;
                      return (
                        <button
                          key={`${c.docId}-${c.ref}`}
                          type="button"
                          onClick={() => jumpTo(c.docId, c.page)}
                          className={`flex w-full items-center justify-between gap-2 rounded border px-2 py-1.5 text-left text-xs transition cursor-pointer ${
                            active
                              ? 'border-[#b8964a] bg-[#b8964a]/20 text-[#111]'
                              : 'border-[#dcd9cf] bg-white text-[#222] hover:border-[#b8964a]'
                          }`}
                        >
                          <div className="min-w-0">
                            <span className="font-bold">{c.ref}</span>{' '}
                            <span className="text-[11px] text-[#444]">{c.title}</span>
                          </div>
                          <span className="shrink-0 rounded bg-[#efeee9] px-1.5 py-0.5 text-[10px] font-semibold tabular-nums text-[#333]">
                            {c.docId} p.{c.page}
                          </span>
                        </button>
                      );
                    })}
                  </div>
                </section>
              )}

              {showVigilances && filtered.vigilances.length > 0 && (
                <section>
                  <div className="mb-1.5 flex items-center gap-1.5 px-1 text-[10px] font-bold tracking-wider uppercase text-[#555]">
                    <AlertTriangle className="h-3 w-3 text-[#b8964a]" />
                    <span>Vigilances ({filtered.vigilances.length})</span>
                  </div>
                  <div className="space-y-1.5">
                    {displayedVigilances.map((v) => (
                      <div
                        key={v.code}
                        className="rounded border border-[#dcd9cf] bg-white p-2 text-xs"
                      >
                        <div className="flex items-start justify-between gap-2">
                          <div className="min-w-0">
                            <span className="font-bold text-[#111]">{v.code}</span>{' '}
                            <span className="text-[11px] text-[#444]">{v.titre}</span>
                          </div>
                          <span
                            className={`shrink-0 rounded border px-1.5 py-0.5 text-[9px] font-bold uppercase ${statusBadgeClass(v.statut)}`}
                          >
                            {v.statut}
                          </span>
                        </div>
                        {(searchQuery.trim().length > 0 || searchTab === 'vigilances') && (
                          <p className="mt-1 line-clamp-3 text-[10px] leading-snug text-[#555]">
                            {v.texte}
                          </p>
                        )}
                        <div className="mt-1.5 flex flex-wrap gap-1">
                          {v.astRef && (
                            <button
                              type="button"
                              onClick={() => jumpTo(v.astRef!.docId, v.astRef!.page)}
                              className="rounded border border-[#b8964a]/60 bg-[#b8964a]/15 px-1.5 py-0.5 text-[10px] font-semibold text-[#5c4814] hover:bg-[#b8964a] hover:text-[#111] cursor-pointer"
                            >
                              Plan *{v.code} ({v.astRef.docId} p.{v.astRef.page})
                            </button>
                          )}
                          {v.ch7Page && (
                            <button
                              type="button"
                              onClick={() => jumpTo(v.ch7Page!.docId, v.ch7Page!.page)}
                              className="rounded border border-[#d4d2c9] bg-[#f8f7f3] px-1.5 py-0.5 text-[10px] font-medium text-[#333] hover:border-[#111] hover:bg-[#111] hover:text-white cursor-pointer"
                            >
                              Fiche {v.ch7Page.docId} p.{v.ch7Page.page}
                            </button>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                </section>
              )}

              {((showPieces && filtered.pieces.length === 0) || !showPieces) &&
                ((showChapters && filtered.chapters.length === 0) || !showChapters) &&
                ((showVigilances && filtered.vigilances.length === 0) || !showVigilances) && (
                  <div className="rounded border border-dashed border-[#c9c6bc] bg-white/70 px-3 py-6 text-center text-xs text-[#666]">
                    Aucun résultat pour « {searchQuery} ».
                  </div>
                )}
            </div>
          </aside>
        )}
      </div>

      {/* Persistent Document & Version Footer */}
      <footer className="flex shrink-0 items-center justify-between gap-3 border-t border-[#d4d2c9] bg-[#f8f7f3] px-4 py-1 text-[11px] text-[#555]">
        <span className="truncate font-medium text-[#222]">
          Escalier Tiny — {activeDoc.id} {DOC_META[activeDoc.id]?.title ?? activeDoc.filename}
          {versionLabel ? ` · ${versionLabel}` : ''}
        </span>
        <span className="shrink-0 tabular-nums text-[#666]">
          {activeDoc.filename} · page {pageIndex + 1} / {activeDoc.pageCount}
        </span>
      </footer>
    </div>
  );
}
