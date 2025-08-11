const magic =
  "y}@z?{|{HtJpy|TgUhQjPlKqIphynJsHw}}JuGwG}}tLmOhXe[`]b[tzn\\tzl]xvn[xwj_}}zvl[}tlOm]}pn_zqmd{}xsmer{|xmfr}zxmfmxm||phwm||z}|{{gwl}WxCxF|y}=";

let output = "";
let counter = 0;

for (let i = 0; i < magic.length; i++) {
  const value = 126 - magic.charCodeAt(i); // ASCII charector ber kora joyechhe
  const char = i % 2 === 1 ? "❤️" : " "; // odd number " @" r eveen number " "

  for (let j = 0; j < value; j++) {
    if (counter === 64) {
      output += "\n";
      counter = 0;
    }
    output += char;
    counter++;
  }
}
console.log(output);
