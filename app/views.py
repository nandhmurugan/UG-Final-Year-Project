from django.shortcuts import render, redirect
from . models import *
from django.contrib import messages
from django.db import connection
def home(request):
	return render(request,'index.html',{})
def dashboard(request):
	return render(request,'dashboard.html',{})
def company_register(request):
	if request.method == 'POST':
		email = request.POST.get('lastname')
		uname = request.POST.get('username')
		psw = request.POST.get('password')
		c_name = request.POST.get('firstname')
		pnum = request.POST.get('mail')
		country = request.POST.get('country')
		state = request.POST.get('state')
		city = request.POST.get('city')
		addr = request.POST.get('addr')
		img = request.FILES['image']
		crt = Shop_Detail.objects.create(company_name=c_name,email=email,
		phone_number=pnum,username=uname,password=psw,image=img,
		country=country,state=state,city=city,company_address=addr)
		if crt:
			messages.success(request,'Registered Successfully')
	return render(request,'register.html',{})

def public_register(request):
	if request.method == 'POST':
		email = request.POST.get('lastname')
		uname = request.POST.get('username')
		psw = request.POST.get('password')
		pnum = request.POST.get('mail')
		country = request.POST.get('country')
		state = request.POST.get('state')
		city = request.POST.get('city')
		addr = request.POST.get('addr')
		img = request.FILES['image']
		crt = Public_Detail.objects.create(email=email,
		phone_number=pnum,username=uname,password=psw,image=img,
		country=country,state=state,city=city,address=addr)
		if crt:
			messages.success(request,'Registered Successfully')
	return render(request,'public_register.html',{})
def company_login(request):
	if request.session.has_key('company'):
		return redirect("dashboard")
	else:
		if request.method == 'POST':
			username = request.POST.get('uname')
			password =  request.POST.get('psw')
			post = Shop_Detail.objects.filter(username=username,password=password)
			if post:
				username = request.POST.get('uname')
				request.session['company'] = username
				a = request.session['company']
				sess = Shop_Detail.objects.only('id').get(username=a).id
				request.session['c_id']=sess
				return redirect("dashboard")
			else:
				messages.success(request, 'Invalid Username or Password')
	return render(request,'company_login.html',{})
def dashboard(request):
	if request.session.has_key('company'):
		return render(request,'dashboard.html',{})
	else:
		return render(request,'company_login.html',{})
def logout(request):
    try:
        del request.session['company']
    except:
     pass
    return render(request, 'company_login.html', {})
def public_login(request):
	if request.session.has_key('public'):
		return redirect("public_dashboard")
	else:
		if request.method == 'POST':
			username = request.POST.get('uname')
			password =  request.POST.get('psw')
			post = Public_Detail.objects.filter(username=username,password=password)
			if post:
				username = request.POST.get('uname')
				request.session['public'] = username
				a = request.session['public']
				sess = Public_Detail.objects.only('id').get(username=a).id
				request.session['p_id']=sess
				return redirect("public_dashboard")
			else:
				messages.success(request, 'Invalid Username or Password')
	return render(request,'public_login.html',{})
def public_dashboard(request):
	if request.session.has_key('public'):
		return render(request,'public_dashboard.html',{})
	else:
		return render(request,'public_login.html',{})
def public_logout(request):
    try:
        del request.session['public']
    except:
     pass
    return render(request, 'public_login.html', {})
def worker_login(request):
	if request.session.has_key('user'):
		return redirect("worker_dashboard")
	else:
		if request.method == 'POST':
			username = request.POST.get('uname')
			password =  request.POST.get('psw')
			post = Worker_Detail.objects.filter(username=username,password=password)
			if post:
				username = request.POST.get('uname')
				request.session['user'] = username
				a = request.session['user']
				sess = Worker_Detail.objects.only('id').get(username=a).id
				request.session['work_id']=sess
				return redirect("worker_dashboard")
			else:
				messages.success(request, 'Invalid Username or Password')
	return render(request,'worker_login.html',{})
def worker_dashboard(request):
	if request.session.has_key('user'):
		return render(request,'worker_dashboard.html',{})
	else:
		return render(request,'worker_login.html',{})
def worker_logout(request):
    try:
        del request.session['user']
    except:
     pass
    return render(request, 'worker_login.html', {})
def add_service(request):
	if request.session.has_key('company'):
		if request.method == 'POST':
			company_id = request.session['c_id']
			sname = request.POST.get('name')
			cover = request.POST.get('cover')
			num = request.POST.get('num')
			ids = Shop_Detail.objects.get(id=int(company_id))
			crt = Service_Detail.objects.create(company_id=ids,
			service_name=sname,price=cover,description=num)
			if crt:
				messages.success(request,'Service Added Successfully')
		return render(request,'add_service.html',{})
	else:
		return render(request,'company_login',{})
def services(request):
	if request.session.has_key('company'):
		company_id = request.session['c_id']
		ids = Shop_Detail.objects.get(id=int(company_id))
		service_name = Service_Detail.objects.filter(company_id=company_id)
		return render(request,'services.html',{'service_name':service_name})
	else:
		return render(request,'company_login.html',{})
def edit_service(request,pk):
	if request.session.has_key('company'):
		services =  Service_Detail.objects.filter(id=int(pk))
		if request.method == 'POST':
			company_id = request.session['c_id']
			sname = request.POST.get('name')
			cover = request.POST.get('cover')
			num = request.POST.get('num')
			ids = Shop_Detail.objects.get(id=int(company_id))
			crt =  Service_Detail.objects.filter(id=int(pk)).update(
			service_name=sname,price=cover,description=num)
			if crt:
				messages.success(request,'Service Updated Successfully')
		return render(request,'edit_service.html',{'services':services})
	else:
		return render(request,'company_login',{})
def delete_service(request,pk):
	if request.session.has_key('company'):
		services =  Service_Detail.objects.filter(id=int(pk)).delete()
		return redirect("services")
	else:
		return render(request,'company_login',{})
def add_worker(request):
	if request.session.has_key('company'):
		company_id = request.session['c_id']
		service_name = Service_Detail.objects.filter(company_id=company_id)
		if request.method == 'POST':
			company_id = request.session['c_id']
			ser_id = request.POST.get('service_id')
			name = request.POST.get('name')
			email = request.POST.get('email')
			ph = request.POST.get('num')
			des = request.POST.get('desi')
			ids = Shop_Detail.objects.get(id=int(company_id))
			sid = Service_Detail.objects.get(id=int(ser_id))
			uname = request.POST.get('uname')
			psw = request.POST.get('psw')
			addr = request.POST.get('addr')
			doj =  request.POST.get('doj')
			crt = Worker_Detail.objects.create(service_id=sid,
			company_id=ids,worker_name=name,email=email,phone_number=ph,permanent_address=addr,
			username=uname,password=psw,designation=des,doj=doj)
			if crt:
				messages.success(request,'Worker Added Successfully')
		return render(request,'add_woker.html',{'service_name':service_name})
	else:
		return render(request,'company_login',{})
def edit_worker(request,pk):
	if request.session.has_key('company'):
		company_id = request.session['c_id']
		service_name = Service_Detail.objects.filter(company_id=company_id)
		worker = Worker_Detail.objects.filter(id=int(pk))
		if request.method == 'POST':
			company_id = request.session['c_id']
			ser_id = request.POST.get('service_id')
			name = request.POST.get('name')
			email = request.POST.get('email')
			ph = request.POST.get('num')
			des = request.POST.get('desi')
			ids = Shop_Detail.objects.get(id=int(company_id))
			sid = Service_Detail.objects.get(id=int(ser_id))
			addr = request.POST.get('addr')
			doj =  request.POST.get('doj')
			crt = Worker_Detail.objects.update(service_id=sid,worker_name=name,email=email,phone_number=ph,permanent_address=addr,
			designation=des)
			if crt:
				messages.success(request,'Worker Updated Successfully')
		return render(request,'edit_worker.html',{'service_name':service_name,'worker':worker})
	else:
		return render(request,'company_login',{})
def workers(request):
	if request.session.has_key('company'):
		company_id = request.session['c_id']
		ids = Shop_Detail.objects.get(id=int(company_id))
		service_name = Worker_Detail.objects.filter(company_id=company_id)
		return render(request,'workers.html',{'service_name':service_name})
	else:
		return render(request,'company_login.html',{})
def delete_worker(request,pk):
	if request.session.has_key('company'):
		services =  Worker_Detail.objects.filter(id=int(pk)).delete()
		return redirect("workers")
	else:
		return render(request,'company_login',{})
def search(request):
	if request.session.has_key('public'):
		public_id = request.session['p_id']
		if request.method == 'GET':
			a = request.GET.get('search')
			ids = Service_Detail.objects.filter(company_id__in=Shop_Detail.objects.filter(city=a))
			return render(request,'search.html',{'ids':ids})
		else:
			return render(request,'search.html',{})
	else:
		return render(request,'public_login.html',{})
def send_query(request,pk):
	if request.session.has_key('public'):
		public_id = request.session['p_id']
		company_id = Shop_Detail.objects.get(id=pk)
		ids = Public_Detail.objects.get(id=int(public_id))
		if request.method == 'POST':
			addr = request.POST.get('addr')
			v_type = request.POST.get('v_type')
			model_name = request.POST.get('model_name')
			msg = request.POST.get('msg')
			crt = Send_query.objects.create(company_id=company_id,
			public_id=ids,addr=addr,v_type=v_type,model_name=model_name,msg=msg)
			if crt:
				messages.success(request,'Your Query Send We will Come Soon Thanks !!!')
		return render(request,'send_query.html',{})
	else:
		return render(request,'public_login.html',{})

def view_querydetails(request):
	if request.session.has_key('company'):
		public_id = request.session['c_id']
		ids = Send_query.objects.filter(company_id=int(public_id))
		cursor =connection.cursor()
		post ='''SELECT f.id,p.username,p.phone_number, f.v_type,f.model_name,f.addr,f.msg,f.date,
		a.status,a.msg,a.payment from app_Public_Detail as p INNER JOIN 
		app_Send_query as f ON p.id=f.public_id_id LEFT JOIN app_Allocate_Worker as a ON
		f.id=a.complain_id_id  where
		f.company_id_id='%d' OR a.status='send'  OR a.status='' ''' % (int(public_id))
		sql=cursor.execute(post)
		row = cursor.fetchall()
		return render(request,'view_querydetails.html',{
		"row":row
		})
	else:
		return render(request,'company_login.html',{})
def allocate_worker(request,pk):
	if request.session.has_key('company') and request.GET.get('query_id'):
		company_id = request.session['c_id']
		enquiry_id = request.GET.get('query_id')
		ids = Send_query.objects.get(id=int(enquiry_id))
		cm_id = Shop_Detail.objects.get(id=int(company_id))
		w_id = Worker_Detail.objects.get(id=int(pk))
		complain = Allocate_Worker.objects.create(company_id=cm_id,complain_id=ids,worker_id=w_id,
		status='send',msg='',payment='')
		if complain:
			return redirect('allocated_details')
			messages.success(request,'Worker Allocated')
	else:
		return render(request,'company_login.html',{})
def allocated_details(request):
	if request.session.has_key('company'):
		company_id = request.session['c_id']
		cm_id = Shop_Detail.objects.get(id=int(company_id))
		complain = Allocate_Worker.objects.filter(company_id=cm_id)
		return render(request,'allocated_details.html',{'ids':complain})
	else:
		return render(request,'company_login.html',{})
def query_status(request):
	if request.session.has_key('user'):
		company_id = request.session['work_id']
		cm_id = Worker_Detail.objects.get(id=int(company_id))
		complain = Allocate_Worker.objects.filter(worker_id=cm_id)
		return render(request,'query_status.html',{'ids':complain})
	else:
		return render(request,'worker_login.html',{})

def manage_query(request):
	if request.session.has_key('public'):
		public_id = request.session['p_id']
		ids = Send_query.objects.filter(public_id=int(public_id))
		return render(request,'manage_query.html',{'ids':ids})
	else:
		return render(request,'public_login.html',{})
def update_work_status(request,pk):
	if request.session.has_key('user'):
		company_id = request.session['work_id']
		ids = Allocate_Worker.objects.filter(id=pk,worker_id=int(company_id))
		if request.method == 'POST':
			status =  request.POST.get('status')
			msg = request.POST.get('msg')
			pay = request.POST.get('payment')
			up = Allocate_Worker.objects.filter(id=pk,worker_id=int(company_id)).update(status=status,msg=msg,payment=pay)
			if up:
				messages.success(request,'Updated Successfully')
		return render(request,'update_work_status.html',{'ids':ids})
	else:
		return render(request,'worker_login.html',{})
def view_mech_status(request,pk):
	if request.session.has_key('public'):
		public_id = request.session['p_id']
		ids = Allocate_Worker.objects.filter(complain_id=int(pk))
		return render(request,'view_mech_status.html',{'ids':ids})
	else:
		return render(request,'public_login.html',{})