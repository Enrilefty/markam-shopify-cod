import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const script = readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0];
new Function(script); // Check syntax for the entire app
const {parse,progress,example,phone} = runInNewContext(
  script.split('let orders=')[0]+';({parse,progress,example,phone})'
);
const demo = parse(example);
assert.equal(demo.length,3);
const header = example.split('\n')[0];
const row = '#44,"A, ""B""",+91 90000 00000,COD,1200,INR,pending,unfulfilled,';
const read = (...rows) => parse(['\uFEFF'+header,...rows].join('\r\n'));
const valid = read(row,row);
assert.equal(valid.length,1);
assert.equal(valid[0].name,'A, "B"');
assert.equal(valid[0].mobile,'919000000000');
assert.equal(phone('123'),'');
assert.equal(phone('9000000000'),'919000000000');
for (const bad of [row+'2026-01-01',row.replace('pending','paid'),
  row.replace('unfulfilled','fulfilled'),row.replace('COD','Card'),
  row.replace('INR','USD'),row.replace('1200','-2')]) {
  assert.equal(read(bad).length,0);
}
assert.throws(()=>parse('invalid'),/Missing column/);
assert.throws(()=>read('"'),/Unclosed/);
valid[0].status='Confirmed';
assert.deepEqual(parse(progress(valid)),valid);
assert.match(progress([{...valid[0], name:'=2+2'}]),/'=2/);
console.log('All COD data checks passed');
