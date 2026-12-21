import { ArrowRight, BarChart3, Database, Layers, MousePointerClick, Moon, Table2 } from 'lucide-react';

import type { PageId } from '@/components/report/shell';

const SECTIONS: { id: Exclude<PageId, 'home'>; number: string; title: string; question: string; contents: string }[] = [
  {
    id: 'executive',
    number: '01',
    title: 'Executive summary',
    question: 'How large is the portfolio and how has it evolved?',
    contents: 'Key indicators, launches by year, portfolio status and composition by category.',
  },
  {
    id: 'portfolio',
    number: '02',
    title: 'Portfolio',
    question: 'Which brands and platforms dominate the catalog?',
    contents: 'Top 15 brands, top 10 operating systems and a comparison table of the top 100 brands.',
  },
  {
    id: 'operations',
    number: '03',
    title: 'Operations',
    question: 'Is the data up to date and is there anything to act on?',
    contents: 'Load freshness, activity by table, load log history and recalled devices.',
  },
];

const TIPS = [
  { icon: MousePointerClick, text: 'Hover over bars and segments to see the exact value.' },
  { icon: Table2, text: 'In tables, click a header to sort or use its menu to filter.' },
  { icon: Layers, text: 'Every chart and table has a button to copy it as an image for a presentation.' },
  { icon: Moon, text: 'Switch between light and dark mode from the side menu.' },
];

export function HomePage({ onNavigate }: { onNavigate: (page: PageId) => void }) {
  return (
    <div className="flex flex-col gap-800">
      <header className="flex flex-col gap-300">
        <p className="text-200 font-semibold uppercase tracking-widest text-gold">Smart Device Analytics</p>
        <h1 className="max-w-4xl font-heading text-hero-900 leading-hero-900 font-semibold text-foreground">
          Executive and operational report on the smart device catalog
        </h1>
        <div className="h-100 w-16 rounded-full bg-gold" aria-hidden />
        <p className="max-w-3xl text-400 leading-400 text-muted-foreground">
          This report summarizes the catalog of smartphones, tablets, wearables and other devices: how many there are,
          which brands and platforms they belong to, how launches have evolved, and whether data loads are up to date.
          Data is queried live every time you open a page.
        </p>
      </header>

      <section className="flex flex-col gap-400" aria-labelledby="home-sections">
        <h2 id="home-sections" className="font-heading text-500 leading-500 font-semibold">
          What you will find
        </h2>
        <div className="grid grid-cols-1 gap-400 lg:grid-cols-3">
          {SECTIONS.map((section) => (
            <button
              key={section.id}
              type="button"
              onClick={() => onNavigate(section.id)}
              className="group flex min-w-0 flex-col gap-300 rounded-xl border bg-card p-600 text-left transition-colors hover:border-gold focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring"
            >
              <span className="font-heading text-hero-800 leading-hero-800 font-semibold text-gold">
                {section.number}
              </span>
              <span className="text-500 leading-500 font-semibold text-card-foreground">{section.title}</span>
              <span className="text-300 leading-300 font-semibold text-foreground">{section.question}</span>
              <span className="text-300 leading-300 text-muted-foreground">{section.contents}</span>
              <span className="mt-auto inline-flex items-center gap-200 pt-200 text-300 font-semibold text-primary">
                Open page
                <ArrowRight className="icon-size-200 transition-transform group-hover:translate-x-1" aria-hidden />
              </span>
            </button>
          ))}
        </div>
      </section>

      <div className="grid grid-cols-1 gap-400 lg:grid-cols-2">
        <section className="flex min-w-0 flex-col gap-400 rounded-xl border bg-card p-600" aria-labelledby="home-guide">
          <h2 id="home-guide" className="flex items-center gap-200 font-heading text-500 leading-500 font-semibold">
            <BarChart3 className="icon-size-300 text-gold" aria-hidden />
            How to use this report
          </h2>
          <ol className="flex flex-col gap-300 text-300 leading-300 text-foreground">
            <li>
              <strong>1. Start with the Executive summary</strong> to get the big picture.
            </li>
            <li>
              <strong>2. Dig into Portfolio</strong> to see which brands and platforms carry the most weight.
            </li>
            <li>
              <strong>3. Check Operations</strong> before presenting figures: confirm the date of the latest load.
            </li>
          </ol>
          <ul className="flex flex-col gap-300 border-t pt-400">
            {TIPS.map(({ icon: Icon, text }) => (
              <li key={text} className="flex items-start gap-300 text-300 leading-300 text-muted-foreground">
                <Icon className="icon-size-200 mt-100 shrink-0 text-gold" aria-hidden />
                <span>{text}</span>
              </li>
            ))}
          </ul>
        </section>

        <section className="flex min-w-0 flex-col gap-400 rounded-xl border bg-card p-600" aria-labelledby="home-data">
          <h2 id="home-data" className="flex items-center gap-200 font-heading text-500 leading-500 font-semibold">
            <Database className="icon-size-300 text-gold" aria-hidden />
            About the data
          </h2>
          <dl className="grid grid-cols-1 gap-300 text-300 leading-300 sm:grid-cols-[auto_1fr]">
            <dt className="font-semibold text-foreground">Source</dt>
            <dd className="text-muted-foreground">Semantic model sm_smart_device_wh (Microsoft Fabric).</dd>
            <dt className="font-semibold text-foreground">Unit</dt>
            <dd className="text-muted-foreground">
              Each device counts once, taken from the latest catalog load. Earlier loads are kept in the model as
              history and are not added on top.
</dd>
            <dt className="font-semibold text-foreground">Year</dt>
            <dd className="text-muted-foreground">Taken from the device's release or announcement date.</dd>
            <dt className="font-semibold text-foreground">Statuses</dt>
            <dd className="text-muted-foreground">Active, Discontinued and Recalled.</dd>
            <dt className="font-semibold text-foreground">Loads</dt>
            <dd className="text-muted-foreground">Come from the gold-layer load log, copied to the warehouse.</dd>
          </dl>
        </section>
      </div>
    </div>
  );
}
