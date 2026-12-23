export const cases: {id:string,title:string}[] = [
  {id:'seyir',title:'Seyir halinde'},
  {id:'sol',title:'Durakta · Sol kapı'},
  {id:'sag',title:'Durakta · Sağ kapı'},
  {id:'terminal',title:'Son durak'},
  {id:'ariza',title:'Teknik arıza'},
  {id:'iptal',title:'Sefer iptali'},
  {id:'anons',title:'Anons'}
]
export const route = {
  line:'T1', direction:'Denizpark', time:'14.26', temperature:'23 °C',
  stops:['Kemer','Çınarönü','Meydan','İskele','Denizpark'], active:2
}
export const stations = {
  sol:{name:'Meydan',transfers:['T2','T4']},
  sag:{name:'İskele',transfers:['T3','T5']},
  terminal:{name:'Denizpark',transfers:['T2','T3']}
}
export const alerts = {
  ariza:{title:'Bu araçta teknik arıza',message:'Araçta bekleyin',detail:'Araç durdu. Sürücü sizi bilgilendirecek.'},
  iptal:{title:'Bu sefer iptal edildi',message:'Sonraki tramvayı bekleyin',detail:'Denizpark yönündeki diğer T1 seferleri devam ediyor.'},
  anons:{title:'İskele durağı kapalı',message:'Meydan’da inin',detail:'İskele için Sahil Caddesi boyunca 400 m yürüyün.'}
}
export const times=['14.20','14.24','14.28','14.31','14.35']
