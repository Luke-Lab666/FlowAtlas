/* Local-only adapter for tools/surge_trace.py. Read the generated catalog from stdin. */
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
try {
  const source = ['networks', 'planner', 'replay'].map(
    n => fs.readFileSync(path.join(__dirname, '../site', n + '.js'), 'utf8')).join('\n');
  const api = vm.runInNewContext(source + '\natlasReplay', {URL});
  const {items, before, after, log, history, commit, base} = JSON.parse(fs.readFileSync(0, 'utf8'));
  const lib = new Map(items.map(item => [item.id,item]));
  const prior = history.find(v => v.version === base || v.commit === base);
  if (base && !prior) throw new Error('Unavailable baseline');
  const parse = (s, version) => api.parse(s, lib, version, {history,commit});
  const a = before === null ? null : parse(before,prior);
  const b = parse(after,null);
  if (!b.rules.length && !b.unknown.length) throw new Error('No rules supplied');
  const inputs = log.flatMap(([host,policy])=>api.traces(JSON.stringify([{host,policy}])));
  const result = api.replay(inputs,a,b);
  result.unreadable = log.length-inputs.length;
  result.unmodeled = {before:a?.unknown || [],after:b.unknown};
  result.extended = {before:a?.notes || [],after:b.notes};
  process.stdout.write(JSON.stringify(result));
} catch {
  process.stderr.write('请检查配置中的 [Rule]、输入格式和历史版本是否存在。\n');
  process.exitCode=1;
}
