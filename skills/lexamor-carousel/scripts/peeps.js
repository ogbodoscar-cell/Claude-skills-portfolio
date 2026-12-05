// usage: node peeps.js cast.json figs.json   (Open Peeps artwork, CC0, through react-peeps)
const fs=require('fs'),R=require('react'),S=require('react-dom/server'),P=require('react-peeps');
const cast=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),out={};
for(const [k,p] of Object.entries(cast)){
  const props=Object.assign({strokeColor:'#101B40',backgroundColor:'#C79A70',style:{width:'100%',height:'100%'}},p);
  out[k]=S.renderToStaticMarkup(R.createElement(P.default,props));
}
fs.writeFileSync(process.argv[3],JSON.stringify(out));
