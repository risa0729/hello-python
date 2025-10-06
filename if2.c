#include<stdio.h>

int main(){
  int candies;
  printf("今日のティラティラちゃんが食べたおやつの数を入力してください");
  scanf("%d",&candies);

  if(candies >= 10){
    printf("ティラティラちゃんはおなかがいっぱいです！");
    printf("あまいものだーいすき🦖");
  }else if (candies >= 5){
    printf("ティラティラちゃんはまだお菓子がほしいみたい！");
    printf("まだおかしたべたいよー🦖");
    
  }else if(candies >= 1){
    printf("ティラティラちゃんはおかしがもっと食べたいみたい！");
    printf("おかしー！グリス饅頭だいすきだよ！🦖");
  }else{
    printf("ティラティラちゃんはおかしがほしいみたい！");
    printf("もうおやすみにしておかしたべよー！🦖");
  }
return 0;
}