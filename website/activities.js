async function loadActivities(){
  const select=document.getElementById('activity-occupation');
  try{
    const response=await fetch('data/processed/work_activities_extension.json');
    if(!response.ok)throw Error('Activity dataset unavailable');
    const extension=await response.json();
    extension.occupations.sort((a,b)=>a.occupation_title.localeCompare(b.occupation_title));
    for(const r of extension.occupations){const option=document.createElement('option');option.value=r.soc_code;option.textContent=r.occupation_title;select.append(option);}
    select.value='29-1141';
    const renderProfile=()=>{
      const r=extension.occupations.find(r=>r.soc_code===select.value);
      const target=document.getElementById('activity-profile');target.replaceChildren();
      for(const f of extension.features){const card=document.createElement('article'),label=document.createElement('h3'),score=document.createElement('p'),meter=document.createElement('meter');label.textContent=f;score.textContent=r.activities[f].toFixed(2)+' / 5';meter.min=1;meter.max=5;meter.value=r.activities[f];meter.setAttribute('aria-label',f+' importance');meter.style.width='100%';card.append(label,score,meter);target.append(card);}
      document.getElementById('activity-dates').textContent='O*NET '+r.onet_code+' · Rating dates: '+r.rating_dates.join(', ')+'. Scale: 1 = not important; 5 = extremely important.';
    };
    select.addEventListener('change',renderProfile);renderProfile();
    const tbody=document.getElementById('activity-models');
    for(const [name,m] of Object.entries(window.courseReporting.extension)){const tr=document.createElement('tr');for(const value of [name,m.r_squared.toFixed(3),m.heteroskedasticity.p_value.toFixed(3),m.loocv_rmse.toFixed(3)]){const td=document.createElement('td');td.textContent=value;tr.append(td);}tbody.append(tr);}
    const baseline=extension.models['Education + group'].loocv_rmse,added=extension.models['Education + group + activities'].loocv_rmse;
    document.getElementById('activity-result').textContent=`The education-and-group benchmark has an error of ${baseline.toFixed(3)} log-wage units. Adding the four activities ${added<baseline?'reduces':'increases'} this to ${added.toFixed(3)}. These new data enrich the occupation profiles, but ${added<baseline?'the improvement needs external validation':'do not improve held-out wage prediction in this sample'}.`;
  }catch(e){document.getElementById('activity-result').textContent='The activity extension could not be loaded. '+e.message;select.disabled=true;}
}
loadActivities();
