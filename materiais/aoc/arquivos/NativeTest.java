import java.io.*;
import java.util.*;
import java.util.prefs.*;
import com.cburch.logisim.Main;
import com.cburch.logisim.file.*;
import com.cburch.logisim.proj.*;
import com.cburch.logisim.circuit.*;
import com.cburch.logisim.comp.Component;
import com.cburch.logisim.std.wiring.Pin;
import com.cburch.logisim.data.Value;

/** Executes the actual Logisim-evolution propagation engine, without a GUI. */
public class NativeTest {
 public static class MemoryFactory implements PreferencesFactory {
  private final Preferences root=new Memory(null, "");
  public Preferences systemRoot(){return root;} public Preferences userRoot(){return root;}
 }
 static class Memory extends AbstractPreferences {
  Map<String,String> values=new HashMap<>(); Map<String,Memory> children=new HashMap<>();
  Memory(AbstractPreferences p,String n){super(p,n);}
  protected void putSpi(String k,String v){values.put(k,v);} protected String getSpi(String k){return values.get(k);}
  protected void removeSpi(String k){values.remove(k);} protected void removeNodeSpi(){}
  protected String[] keysSpi(){return values.keySet().toArray(new String[0]);}
  protected String[] childrenNamesSpi(){return children.keySet().toArray(new String[0]);}
  protected AbstractPreferences childSpi(String n){return children.computeIfAbsent(n,k->new Memory(this,k));}
  protected void syncSpi(){} protected void flushSpi(){}
 }
 static class Bench {
  CircuitState state; Map<String,Component> pins=new HashMap<>(); Map<String,Integer> last=new HashMap<>();
  Bench(Project p,Circuit c){state=new CircuitState(p,c);for(var x:c.getNonWires())if(x.getFactory() instanceof Pin)pins.put(x.getLocation().toString(),x);}
  Component pin(int x,int y){var c=pins.get("("+x+","+y+")");if(c==null)throw new RuntimeException("No pin "+x+","+y+" "+pins.keySet());return c;}
  void set(int x,int y,int v){String key=x+","+y;if(Objects.equals(last.get(key),v))return;last.put(key,v);var s=state.getInstanceState(pin(x,y));Pin.FACTORY.setValue(s,v==0?Value.FALSE:Value.TRUE);state.markComponentAsDirty(pin(x,y));}
  int get(int x,int y){var v=Pin.FACTORY.getValue(state.getInstanceState(pin(x,y)));if(!v.isFullyDefined())throw new RuntimeException("Undefined "+x+","+y+"="+v);return (int)v.toLongValue();}
  void run(){state.getPropagator().propagate();if(state.getPropagator().isOscillating())throw new RuntimeException("Oscillation");}
 }
 static long vectors=0, errors=0, sltWrong=0; static int shown=0;
 static void check(int actual,int expected,String context){if(actual!=expected){errors++;if(shown++<15)System.out.println("FAIL,"+context+","+actual+","+expected);}}
 public static void main(String[] args)throws Exception {
  System.setProperty("java.util.prefs.PreferencesFactory",MemoryFactory.class.getName());Main.headless=true;
  var file=new Loader(null).openLogisimFile(new File(args[0]));var project=new Project(file);
  boolean corrected=args.length>1 && args[1].equals("corrected");
  for(var circuit:file.getCircuits()){
   String name=circuit.getName(); boolean wrapper=name.equals("Uso4Bits");
   Bench b=new Bench(project,circuit);
   if(name.equals("ULA")){
    int[][] input={{120,370},{120,410},{160,140},{200,140},{490,140},{830,130},{890,130},{120,740}};
    for(int n=0;n<256;n++){
     for(int i=0;i<8;i++)b.set(input[i][0],input[i][1],n>>i&1);b.run();
     int a=(n&1)^((n>>2)&1),bb=((n>>1)&1)^((n>>3)&1),sum=a+bb+((n>>4)&1),mode=(((n>>5)&1)<<1)|((n>>6)&1);
     int expected=mode==0?(a&bb):mode==1?(a|bb):mode==2?(sum&1):((n>>7)&1);
     check(b.get(1170,510),expected,"cell S "+n);check(b.get(690,820),sum>>1,"cell carry "+n);check(b.get(760,820),sum&1,"cell ADD "+n);
     check(b.get(160,820),(n>>2)&1,"invA passthrough");check(b.get(200,820),(n>>3)&1,"invB passthrough");check(b.get(830,820),(n>>5)&1,"M1 passthrough");check(b.get(890,820),(n>>6)&1,"M0 passthrough");vectors++;
    }
    System.out.println("CELL_DONE,256");continue;
   }
   int w=wrapper||name.startsWith("L_4bits")?4:8,mask=(1<<w)-1,sign=1<<(w-1);long before=vectors,wrongBefore=sltWrong,errBefore=errors;
   // Pin coordinates preserve bit order independently of converted or duplicate labels.
   int[][] outs=wrapper?new int[][]{{420,440},{330,440},{240,440},{140,440}}:w==4?new int[][]{{1170,980},{1110,980},{1050,980},{990,980}}:new int[][]{{600,430},{540,430},{480,430},{420,430},{350,430},{290,430},{220,430},{150,430}};
   Set<Integer> pairs=new LinkedHashSet<>();
   if(w==4)for(int i=0;i<256;i++)pairs.add(i);
   else{
    for(int i=0;i<256;i++)pairs.add((((i*73+127)&255)<<8)|i);
    int[] edges={0,1,2,3,7,15,31,63,64,85,126,127,128,129,170,254,255};
    for(int a:edges)for(int bb:edges)pairs.add((a<<8)|bb);
    Random random=new Random(20261029L);for(int i=0;i<1024;i++)pairs.add(random.nextInt(65536));
   }
   for(int pair:pairs){
    int a=pair>>w,bb=pair&mask;
    for(int op=0;op<5;op++){
     for(int i=0;i<w;i++){
      if(wrapper){int[] xs={430,340,250,150};b.set(xs[i],190,(a>>i)&1);b.set(xs[i],310,(bb>>i)&1);b.set(620,690,0);}
      else if(w==4){b.set(160,140+210*i,(a>>i)&1);b.set(160,170+210*i,(bb>>i)&1);if(i>0)b.set(220,230+210*i,0);}
      else {int[] xs={610,550,490,430,360,300,230,160};b.set(xs[i],170,(a>>i)&1);b.set(xs[i],280,(bb>>i)&1);if(i>0)b.set(690,260+200*i,0);}
     }
     int inv=op>=3?1:0, mode=op==0?0:op==1?1:op==4?3:2;
     if(wrapper){b.set(690,230,0);b.set(730,230,inv);b.set(930,230,mode>>1);b.set(960,230,mode&1);}
     else if(w==4){b.set(260,60,0);b.set(300,60,inv);b.set(480,60,mode>>1);b.set(520,60,mode&1);}
     else {b.set(740,90,0);b.set(780,90,inv);b.set(960,90,mode>>1);b.set(1000,90,mode&1);}
     b.run();int result=0;for(int i=0;i<w;i++)result|=b.get(outs[i][0],outs[i][1])<<i;
     int sa=a<sign?a:a-(1<<w),sb=bb<sign?bb:bb-(1<<w),less=sa<sb?1:0,raw=((a-bb)&sign)!=0?1:0;
     int expected=op==0?(a&bb):op==1?(a|bb):op==2?((a+bb)&mask):op==3?((a-bb)&mask):corrected?less:raw;
     check(result,expected,w+"bits a="+a+" b="+bb+" op="+op);
     int zero=b.get(wrapper?1040:w==4?1360:1650,wrapper?690:w==4?320:410);check(zero,result==0?1:0,"zero "+name+" "+pair+" "+op);
     int carry=b.get(wrapper?60:w==4?850:70,wrapper?110:w==4?980:70),sum=a+(inv==1?(bb^mask):bb)+inv;
     check(carry,sum>>w,"Cout "+name+" "+pair+" "+op);
     if(corrected && !wrapper){int rhs=inv==1?bb^mask:bb,overflow=(((a&(sign-1))+(rhs&(sign-1))+inv)>>(w-1))^(sum>>w);
      var flag=b.state.getValue(com.cburch.logisim.data.Location.create(w==4?1600:1850,w==4?650:750,true));
      if(!flag.isFullyDefined())throw new RuntimeException("Undefined overflow");check((int)flag.toLongValue(),overflow,"Overflow "+name+" "+pair+" "+op);
     }
     check(b.get(wrapper?1040:w==4?1360:1650,wrapper?660:w==4?200:230),result&1,"S0 mirror "+name);
     if(op==4 && result!=less)sltWrong++;
     if(op==4 && !wrapper && ((w==4 && ((a==7&&bb==15)||(a==8&&bb==1)||(a==3&&bb==5)||(a==5&&bb==3)||(a==8&&bb==7)||(a==7&&bb==8)||(a==0&&bb==0))) || (w==8&&((a==127&&bb==255)||(a==128&&bb==1)||(a==3&&bb==5)||(a==5&&bb==3)||(a==128&&bb==127)||(a==127&&bb==128)||(a==0&&bb==0)))))
      System.out.println("CASE,"+w+","+sa+","+sb+","+((a-bb)&mask)+","+(sa-sb < -sign || sa-sb >= sign?1:0)+","+raw+","+less+","+result+","+zero+","+carry);
     vectors++;
    }
   }
   System.out.println("WORD_DONE,"+(wrapper?"Uso4Bits":w+"bits")+",pairs="+pairs.size()+",vectors="+(vectors-before)+",errors="+(errors-errBefore)+",signed_slt_mismatches="+(sltWrong-wrongBefore));
  }
  System.out.println("SUMMARY,vectors="+vectors+",errors="+errors+",signed_slt_mismatches="+sltWrong+",corrected="+corrected);System.exit(errors==0?0:1);
 }
}


