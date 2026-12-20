const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const vm = require('node:vm');
const items = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const source = name => fs.readFileSync(path.join(__dirname, '../site', name), 'utf8');
const {ruleMatcher, planRules} = vm.runInNewContext(
  source('networks.js') + '\n' + source('planner.js') + '\n({ruleMatcher, planRules})', {URL}
);
function row(name, policy = 'Test') {
  const item = items.find(i => i.id === 'Bundles/RuleSet/' + name + '.list' || i.id === name);
  assert(item, name);
  return {item, policy};
}
const rows = [row('Google'), row('Gemini'), row('YouTube')];
assert.equal(planRules.inspect(rows).conflicts[0].count, 16);
const sorted = planRules.suggest(rows);
assert.equal(sorted[2].item.name, 'Google');
assert.equal(planRules.inspect(sorted).conflicts.length, 0);
const apple = planRules.suggest([row('Apple'), row('Surge/Apple/AppStore.list'), row('Apple-CDN'),
                                row('Specific/Apple/TestFlight.list')]);
const first = host => apple.find(x => x.item.rules.some(ruleMatcher(host))).item.name;
assert.equal(first('beta.itunes.apple.com'), 'TestFlight');
assert.equal(first('is1.mzstatic.com'), 'Apple-CDN');
assert.equal(first('buy.itunes.apple.com'), 'AppStore');
assert.equal(first('appleid.cdn-apple.com'), 'Apple');
assert.equal(planRules.lineFor(row('Google', 'two words'), 'pages', '', true),
  'DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/Google.list,"two words",extended-matching');
assert.match(planRules.lineFor(row('Apple'), 'pin', 'a'.repeat(40), false), /^RULE-SET,.*\/a{40}\/Bundles\/RuleSet\/Apple.list,Test$/);
for (const text of ['bad,name', 'a\nb', '#abc', 'a//b', '  ']) {
  assert.equal(planRules.lineFor(row('Google', text), 'pages', '', false), '');
}
const data = planRules.inspect([...rows, row('Network-DNS')]);
const check = planRules.compare('DOMAIN,gemini.google.com\n.example.test\nIP-CIDR,8.8.8.8/32\nIP-CIDR6,2606:4700:4700::1111/128\nIP-CIDR,8.8.8.0/24\nDOMAIN-KEYWORD,google\nRULE-SET,https://example.test/a?secret=xyz,DIRECT',data.index);
assert.equal(check.covered, 3);
assert.equal(check.total, 5);
assert.equal(check.skipped, 2);
assert(!JSON.stringify(check).includes('secret'));

// Every domain value in the catalog must select a genuine matching line.
const domains = new Set(items.flatMap(item => item.rules.filter(r => r.startsWith('DOMAIN')).map(r => r.split(',')[1])));
const indexes = items.map(item => new Set(item.rules));
for (const host of domains) {
  const matches = ruleMatcher(host);
  const parts = host.split('.');
  const valid = ['DOMAIN,' + host, ...parts.map((_,i) => 'DOMAIN-SUFFIX,' + parts.slice(i).join('.'))];
  items.forEach((item, i) => {
    const hit = item.rules.find(matches);
    const expected = valid.some(r => indexes[i].has(r));
    if (hit ? !valid.includes(hit) : expected) assert.fail(host + ' / ' + item.id + ' / ' + hit);
  });
}
