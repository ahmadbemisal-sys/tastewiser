import 'package:flutter_test/flutter_test.dart';
import 'package:tastewiser/planner.dart';
void main(){test('BMI formula',()=>expect(bmi(70,175),closeTo(22.857,0.01)));test('maintenance calories',()=>expect(energy(70,175,30,5,1.2,0),1979));test('vegan excludes animal products',()=>expect(matching('Dinner','Vegan','','Balanced','Moderate').every((m)=>m.vegan),true));test('avoidance excludes matching ingredient',()=>expect(matching('Lunch','Any','soy','Balanced','Moderate').every((m)=>!m.ingredients.contains('soy')),true));}
