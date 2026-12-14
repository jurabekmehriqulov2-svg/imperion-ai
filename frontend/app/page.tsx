import {
  Activity,
  Bot,
  Building2,
  CheckCircle2,
  Clock3,
  Instagram,
  Youtube,
  Users,
  Wallet,
  ArrowUpRight,
  ShieldCheck,
  Network,
  LayoutDashboard,
} from "lucide-react";

const stats = [
  { title: "Jami AI xodimlar", value: "112", detail: "Rejalashtirilgan tarkib", icon: Users },
  { title: "Instagram jamoalari", value: "04", detail: "Alohida jamoalar", icon: Instagram },
  { title: "YouTube jamoalari", value: "04", detail: "Alohida jamoalar", icon: Youtube },
  { title: "Markaziy boshqaruv", value: "12", detail: "HQ xodimlari", icon: Building2 },
];

const departments = [
  { name: "Instagram 01", platform: "Instagram", employees: 12, status: "Rejalashtirilgan" },
  { name: "Instagram 02", platform: "Instagram", employees: 12, status: "Rejalashtirilgan" },
  { name: "Instagram 03", platform: "Instagram", employees: 12, status: "Rejalashtirilgan" },
  { name: "Instagram 04", platform: "Instagram", employees: 12, status: "Rejalashtirilgan" },
  { name: "YouTube 01", platform: "YouTube", employees: 13, status: "Rejalashtirilgan" },
  { name: "YouTube 02", platform: "YouTube", employees: 13, status: "Rejalashtirilgan" },
  { name: "YouTube 03", platform: "YouTube", employees: 13, status: "Rejalashtirilgan" },
  { name: "YouTube 04", platform: "YouTube", employees: 13, status: "Rejalashtirilgan" },
];

function SectionTitle({
  title,
  subtitle,
}: {
  title: string;
  subtitle: string;
}) {
  return (
    <div className="mb-5">
      <h2 className="text-lg font-semibold text-white">{title}</h2>
      <p className="mt-1 text-sm text-[#8993a5]">{subtitle}</p>
    </div>
  );
}

export default function Home() {
  return (
    <main className="container">
      <header className="flex flex-wrap items-center justify-between gap-4 border-b border-[#252d3b] pb-6">
        <div className="flex items-center gap-3">
          <div className="flex h-12 w-12 items-center justify-center rounded-xl border border-[#80683f] bg-[#211b11]">
            <Bot size={27} className="text-[#d6ad62]" />
          </div>
          <div>
            <h1 className="text-xl font-extrabold tracking-[0.16em] text-[#f0d49b]">
              IMPERION AI
            </h1>
            <p className="mt-1 text-xs tracking-wide text-[#8993a5]">
              KORPORATIV BOSHQARUV TIZIMI
            </p>
          </div>
        </div>

        <div className="flex items-center gap-3 rounded-full border border-[#252d3b] bg-[#11151e] px-4 py-2">
          <span className="h-2 w-2 rounded-full bg-[#d6ad62]" />
          <span className="text-xs text-[#c5cad3]">Dastlabki versiya</span>
        </div>
      </header>

      <section className="py-9">
        <p className="mb-3 text-xs font-semibold uppercase tracking-[0.2em] text-[#d6ad62]">
          Boshqaruv markazi
        </p>
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <h2 className="text-3xl font-bold tracking-tight sm:text-4xl">
              Xush kelibsiz
            </h2>
            <p className="mt-3 max-w-2xl text-sm leading-6 text-[#8993a5]">
              IMPERION AI kompaniyasining barcha bo‘limlari, AI xodimlari,
              vazifalari va moliyaviy jarayonlarini yagona markazdan boshqaring.
            </p>
          </div>
          <div className="rounded-xl border border-[#80683f] bg-[#211b11] px-4 py-3">
            <p className="text-xs text-[#a99a7e]">Asosiy boshqaruv</p>
            <p className="mt-1 font-semibold text-[#f0d49b]">Kompaniya egasi</p>
          </div>
        </div>
      </section>

      <section className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
        {stats.map((stat) => {
          const Icon = stat.icon;
          return (
            <div
              key={stat.title}
              className="rounded-2xl border border-[#252d3b] bg-[#11151e] p-5"
            >
              <div className="flex items-center justify-between">
                <span className="text-sm text-[#8993a5]">{stat.title}</span>
                <Icon size={20} className="text-[#d6ad62]" />
              </div>
              <p className="mt-5 text-3xl font-bold text-white">{stat.value}</p>
              <p className="mt-2 text-xs text-[#8993a5]">{stat.detail}</p>
            </div>
          );
        })}
      </section>

      <section className="mt-10">
        <SectionTitle
          title="Kompaniya bo‘limlari"
          subtitle="Har bir ijtimoiy tarmoq uchun alohida AI jamoasi."
        />

        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 xl:grid-cols-4">
          {departments.map((department) => (
            <div
              key={department.name}
              className="rounded-2xl border border-[#252d3b] bg-[#11151e] p-5 transition hover:border-[#80683f]"
            >
              <div className="flex items-center justify-between">
                {department.platform === "Instagram" ? (
                  <Instagram size={21} className="text-[#d6ad62]" />
                ) : (
                  <Youtube size={21} className="text-[#d6ad62]" />
                )}
                <span className="rounded-full border border-[#80683f] px-2 py-1 text-[10px] text-[#d6ad62]">
                  {department.status}
                </span>
              </div>
              <h3 className="mt-5 font-semibold text-white">{department.name}</h3>
              <p className="mt-2 text-sm text-[#8993a5]">
                {department.employees} ta AI xodim
              </p>
              <div className="mt-5 flex items-center justify-between border-t border-[#252d3b] pt-4 text-xs text-[#8993a5]">
                <span>Jamoa tafsilotlari</span>
                <ArrowUpRight size={16} />
              </div>
            </div>
          ))}
        </div>
      </section>

      <section className="mt-10 grid grid-cols-1 gap-4 lg:grid-cols-2">
        <div className="rounded-2xl border border-[#252d3b] bg-[#11151e] p-6">
          <div className="flex items-center gap-3">
            <Network className="text-[#d6ad62]" size={22} />
            <h3 className="font-semibold">Markaziy AI boshqaruv</h3>
          </div>
          <p className="mt-3 text-sm leading-6 text-[#8993a5]">
            Markaziy AI miya buyruqlarni tahlil qiladi, vazifalarni tegishli
            bo‘limlarga taqsimlaydi va bajarilish jarayonini nazorat qiladi.
          </p>
          <div className="mt-5 flex items-center gap-2 text-xs text-[#d6ad62]">
            <Clock3 size={15} />
            <span>Integratsiya ishlab chiqish bosqichida</span>
          </div>
        </div>

        <div className="rounded-2xl border border-[#80683f] bg-[#17150f] p-6">
          <div className="flex items-center gap-3">
            <ShieldCheck className="text-[#d6ad62]" size={22} />
            <h3 className="font-semibold">Majburiy tasdiqlash tizimi</h3>
          </div>
          <p className="mt-3 text-sm leading-6 text-[#c0b49c]">
            Hech qanday video foydalanuvchi tasdig‘isiz Instagram yoki
            YouTube’da avtomatik e’lon qilinmaydi.
          </p>
          <div className="mt-5 flex items-center gap-2 text-xs text-[#d6ad62]">
            <CheckCircle2 size={15} />
            <span>Nashrdan oldin egasining roziligi shart</span>
          </div>
        </div>
      </section>

      <section className="mt-10 rounded-2xl border border-[#252d3b] bg-[#11151e] p-6">
        <div className="flex items-center gap-3">
          <LayoutDashboard size={21} className="text-[#d6ad62]" />
          <h3 className="font-semibold">Tizim holati</h3>
        </div>
        <div className="mt-5 grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div>
            <p className="text-xs text-[#8993a5]">Vazifalar</p>
            <p className="mt-2 text-sm font-medium">Hali ulanmagan</p>
          </div>
          <div>
            <p className="text-xs text-[#8993a5]">Moliyaviy modul</p>
            <p className="mt-2 text-sm font-medium">Ishlab chiqilmoqda</p>
          </div>
          <div>
            <p className="text-xs text-[#8993a5]">Telegram integratsiyasi</p>
            <p className="mt-2 text-sm font-medium">Hali ulanmagan</p>
          </div>
        </div>
      </section>

      <footer className="mt-12 flex flex-wrap items-center justify-between gap-3 border-t border-[#252d3b] py-6 text-xs text-[#697386]">
        <span>IMPERION AI © 2026</span>
        <span>Yagona boshqaruv. Cheksiz imkoniyat.</span>
      </footer>
    </main>
  );
}
