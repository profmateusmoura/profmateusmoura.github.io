import java.io.File;
import java.security.MessageDigest;
import java.util.HexFormat;
import com.cburch.logisim.Main;
import com.cburch.logisim.file.Loader;
import com.cburch.logisim.proj.Project;
import com.cburch.logisim.circuit.Circuit;
import com.cburch.logisim.comp.Component;
import com.cburch.logisim.std.wiring.Pin;
import com.cburch.logisim.data.Value;
import com.cburch.logisim.data.Location;

/** Every ordered pair A,B in 0..255, for one selected operation, in the native engine. */
public class Exhaustive8 {
 static long failures=0,checks=0;
 static int operandA,operandB;
 static void check(int actual,int expected,String signal){
  checks++;
  if(actual!=expected){failures++;if(failures<=20)System.out.println("FAIL,"+operandA+","+operandB+","+signal+","+actual+","+expected);}
 }
 static int read(NativeTest.Bench bench,Component pin){
  Value v=Pin.FACTORY.getValue(bench.state.getInstanceState(pin));
  if(!v.isFullyDefined())throw new IllegalStateException("Undefined pin "+pin.getLocation()+" at A="+operandA+",B="+operandB);
  return (int)v.toLongValue();
 }
 public static void main(String[] args)throws Exception{
  System.setProperty("java.util.prefs.PreferencesFactory",NativeTest.MemoryFactory.class.getName());Main.headless=true;
  String op=args[1];int inv,mode;
  switch(op){case "AND":inv=0;mode=0;break;case "OR":inv=0;mode=1;break;case "ADD":inv=0;mode=2;break;case "SUB":inv=1;mode=2;break;case "SLT":inv=1;mode=3;break;default:throw new IllegalArgumentException("Operation: "+op);}
  var file=new Loader(null).openLogisimFile(new File(args[0]));var project=new Project(file);
  Circuit circuit=file.getCircuits().stream().filter(c->c.getName().startsWith("L_8bits")||c.getName().equals("8bits")).findFirst().orElseThrow();
  var bench=new NativeTest.Bench(project,circuit);
  bench.set(740,90,0);bench.set(780,90,inv);bench.set(960,90,mode>>1);bench.set(1000,90,mode&1);
  for(int i=1;i<8;i++)bench.set(690,260+200*i,0);
  int[] xs={610,550,490,430,360,300,230,160},ox={600,540,480,420,350,290,220,150};
  Component[] outputs=new Component[8];for(int i=0;i<8;i++)outputs[i]=bench.pin(ox[i],430);
  Component coutPin=bench.pin(70,70),zeroPin=bench.pin(1650,410),mirrorPin=bench.pin(1650,230);
  var digest=MessageDigest.getInstance("SHA-256");boolean[] seen=new boolean[65536];long pairs=0,start=System.nanoTime();
  for(int a=0;a<256;a++){
   operandA=a;for(int i=0;i<8;i++)bench.set(xs[i],170,(a>>i)&1);
   for(int b=0;b<256;b++){
    operandB=b;int index=(a<<8)|b;if(seen[index])throw new IllegalStateException("Duplicate pair");seen[index]=true;
    for(int i=0;i<8;i++)bench.set(xs[i],280,(b>>i)&1);
    bench.run();int result=0;for(int i=0;i<8;i++)result|=read(bench,outputs[i])<<i;
    int signedA=(byte)a,signedB=(byte)b,wide=inv==1?signedA-signedB:signedA+signedB;
    int expected;switch(op){case "AND":expected=a&b;break;case "OR":expected=a|b;break;case "ADD":expected=(a+b)&255;break;case "SUB":expected=(a-b)&255;break;default:expected=signedA<signedB?1:0;}
    int carry=read(bench,coutPin),zero=read(bench,zeroPin),mirror=read(bench,mirrorPin);
    Value flag=bench.state.getValue(Location.create(1850,750,true));
    if(!flag.isFullyDefined())throw new IllegalStateException("Undefined Overflow at A="+a+",B="+b);
    int overflow=(int)flag.toLongValue();
    check(result,expected,"S");check(carry,(a+(inv==1?(b^255):b)+inv)>>8,"Cout");
    check(zero,expected==0?1:0,"Zero");check(overflow,wide < -128||wide >127?1:0,"Overflow");check(mirror,expected&1,"S0");
    digest.update(new byte[]{(byte)a,(byte)b,(byte)result,(byte)carry,(byte)zero,(byte)overflow,(byte)mirror});pairs++;
   }
   if((a&15)==15){System.out.println("PROGRESS,"+op+",pairs="+pairs+",errors="+failures);System.out.flush();}
  }
  for(boolean visited:seen)if(!visited)throw new IllegalStateException("Missing pair");
  if(pairs!=65536||checks!=327680)throw new IllegalStateException("Incomplete coverage");
  System.out.println("EXHAUSTIVE_DONE,operation="+op+",pairs="+pairs+",vectors="+pairs+",checks="+checks+",errors="+failures+",observations_sha256="+HexFormat.of().formatHex(digest.digest())+",seconds="+((System.nanoTime()-start)/1_000_000_000L));
  System.exit(failures==0?0:1);
 }
}
