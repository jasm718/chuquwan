import { Button } from "@/components/ui/button";

function App() {
  return (
    <main className="min-h-screen bg-slate-50 px-6 py-10 text-slate-900">
      <div className="mx-auto flex w-full max-w-4xl flex-col gap-8">
        <header className="space-y-3">
          <p className="text-sm font-medium uppercase tracking-[0.24em] text-slate-500">
            Travel Agent MVP
          </p>
          <div className="space-y-2">
            <h1 className="text-4xl font-semibold tracking-tight text-slate-950">
              出行 Agent
            </h1>
            <p className="max-w-2xl text-base leading-7 text-slate-600">
              说一句模糊的话，比如“周末想出去逛逛”，系统会逐步补齐信息，并在校验天气、路线和地点状态后给你 2-3 个可执行方案。
            </p>
          </div>
        </header>

        <section className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="flex flex-col gap-4">
            <div className="rounded-2xl bg-slate-100 px-4 py-3 text-sm text-slate-700">
              你可以先试试：“我周末想出去逛逛”
            </div>
            <div className="flex flex-col gap-3 sm:flex-row">
              <input
                className="h-12 flex-1 rounded-2xl border border-slate-200 bg-white px-4 text-sm outline-none transition focus:border-slate-400"
                placeholder="说一句你想去做什么"
              />
              <Button className="h-12 rounded-2xl px-6">发送</Button>
            </div>
          </div>
        </section>
      </div>
    </main>
  );
}

export default App;
