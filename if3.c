/*お菓子の数をユーザーに入力してもらってその値によって、いろんなメッセージを表示する。
ユーザーがYを入力したら、もう一度お菓子の数を聞くループ
Nが入力されたら「またねー！」と表示して処理を終了する*/

#include <stdio.h>

int main(){
  int candies;
  char repeat;

  do
  {
    printf("今日のティラティラちゃんが食べたおやつの数を入力してください！\n");
    scanf("%d",&candies);

    if(candies >= 10){
      printf("ティラティラちゃんはおなかがいっぱいです！\n");
      printf("あまいものだーいすき！🦖\n");
    }else if(candies >= 5){
    printf("ティラティラちゃんはまだお菓子がほしいみたい！\n");
    printf("まだおかしたべたいよー！🦖\n");
  } else if(candies >= 1){
    printf("ティラティラちゃんはおかしがもっと食べたいみたい！\n");
    printf("おかしー！グリス饅頭だいすきだよ！🦖\n");
  }else{
    printf("ティラティラちゃんはおかしがほしいみたい！\n");
    printf("もうおやすみにしておかしたべよー！🦖\n");
  }

  //ティラティラちゃんがおかわりするか聞く
  printf("\nティラティラちゃん「おかわりする？(Y/N)」 :");
  scanf(" %c",&repeat);

  }while(repeat == 'Y' || repeat == 'y');

  printf("\nティラティラちゃん「またねー！ばいばーい🦖💖」\n");

  return 0;

  
}