from app import create_app, db
from models import Question

app = create_app()




questions = [
    # Easy (15)
    {"question":"Which energy source is renewable?","option1":"Solar","option2":"Coal","option3":"Oil","answer":"Solar","difficulty":"Easy","coins":5},
    {"question":"Process of converting waste to reusable materials?","option1":"Recycling","option2":"Composting","option3":"Incineration","answer":"Recycling","difficulty":"Easy","coins":5},
    {"question":"Which gas causes global warming?","option1":"Carbon Dioxide","option2":"Oxygen","option3":"Nitrogen","answer":"Carbon Dioxide","difficulty":"Easy","coins":5},
    {"question":"Biodegradable material?","option1":"Banana Peel","option2":"Plastic Bag","option3":"Styrofoam","answer":"Banana Peel","difficulty":"Easy","coins":5},
    {"question":"Which reduces plastic use?","option1":"Reusable bags","option2":"Plastic straws","option3":"Single-use bottles","answer":"Reusable bags","difficulty":"Easy","coins":5},
    {"question":"What does 'Reduce' in 3Rs mean?","option1":"Use less","option2":"Reuse","option3":"Recycle","answer":"Use less","difficulty":"Easy","coins":5},
    {"question":"Most recycled material?","option1":"Paper","option2":"Glass","option3":"Aluminum","answer":"Paper","difficulty":"Easy","coins":5},
    {"question":"Which is a renewable energy source?","option1":"Wind","option2":"Coal","option3":"Oil","answer":"Wind","difficulty":"Easy","coins":5},
    {"question":"Main component of natural gas?","option1":"Methane","option2":"Ethanol","option3":"Propane","answer":"Methane","difficulty":"Easy","coins":5},
    {"question":"Non-renewable resource?","option1":"Coal","option2":"Solar","option3":"Wind","answer":"Coal","difficulty":"Easy","coins":5},
    {"question":"Sustainable farming method?","option1":"Crop Rotation","option2":"Monoculture","option3":"Slash and Burn","answer":"Crop Rotation","difficulty":"Easy","coins":5},
    {"question":"What helps conserve water?","option1":"Fix leaks","option2":"Leave taps open","option3":"Overwatering plants","answer":"Fix leaks","difficulty":"Easy","coins":5},
    {"question":"Which of these reduces carbon footprint?","option1":"Walk/bike","option2":"Use car for short trips","option3":"Use airplane","answer":"Walk/bike","difficulty":"Easy","coins":5},
    {"question":"Which is a sustainable transportation mode?","option1":"Bus","option2":"Car alone","option3":"Motorbike","answer":"Bus","difficulty":"Easy","coins":5},
    {"question":"Which source is clean energy?","option1":"Solar","option2":"Coal","option3":"Oil","answer":"Solar","difficulty":"Easy","coins":5},

    # Medium (20)
    {"question":"Primary effect of deforestation?","option1":"Loss of biodiversity","option2":"Increased rainfall","option3":"Soil fertility","answer":"Loss of biodiversity","difficulty":"Medium","coins":10},
    {"question":"Primary cause of ocean acidification?","option1":"CO2 emissions","option2":"Oil spills","option3":"Plastic pollution","answer":"CO2 emissions","difficulty":"Medium","coins":10},
    {"question":"Sustainable agriculture practice?","option1":"Crop rotation","option2":"Monoculture","option3":"Slash and burn","answer":"Crop rotation","difficulty":"Medium","coins":10},
    {"question":"Primary energy source for Earth's climate?","option1":"Sun","option2":"Moon","option3":"Earth","answer":"Sun","difficulty":"Medium","coins":10},
    {"question":"Major contributor to air pollution?","option1":"Vehicles","option2":"Trees","option3":"Wind","answer":"Vehicles","difficulty":"Medium","coins":10},
    {"question":"Which reduces landfill waste?","option1":"Composting","option2":"Throwing trash","option3":"Burning","answer":"Composting","difficulty":"Medium","coins":10},
    {"question":"Which energy is clean and renewable?","option1":"Hydropower","option2":"Coal","option3":"Oil","answer":"Hydropower","difficulty":"Medium","coins":10},
    {"question":"Which reduces global warming?","option1":"Plant trees","option2":"Cut trees","option3":"Burn coal","answer":"Plant trees","difficulty":"Medium","coins":10},
    {"question":"Sustainable water use?","option1":"Collect rainwater","option2":"Leave taps open","option3":"Waste water","answer":"Collect rainwater","difficulty":"Medium","coins":10},
    {"question":"Eco-friendly transportation?","option1":"Bike","option2":"Car alone","option3":"Motorbike","answer":"Bike","difficulty":"Medium","coins":10},
    {"question":"What reduces CO2 emissions?","option1":"Public transport","option2":"Driving alone","option3":"Burning trash","answer":"Public transport","difficulty":"Medium","coins":10},
    {"question":"Which helps soil health?","option1":"Organic fertilizers","option2":"Chemical fertilizers","option3":"Deforestation","answer":"Organic fertilizers","difficulty":"Medium","coins":10},
    {"question":"Energy from water?","option1":"Hydropower","option2":"Coal","option3":"Oil","answer":"Hydropower","difficulty":"Medium","coins":10},
    {"question":"Which practice is sustainable?","option1":"Rainwater harvesting","option2":"Waste water dumping","option3":"Overuse water","answer":"Rainwater harvesting","difficulty":"Medium","coins":10},
    {"question":"Which reduces plastic pollution?","option1":"Reusable bottles","option2":"Plastic bags","option3":"Plastic straws","answer":"Reusable bottles","difficulty":"Medium","coins":10},
    {"question":"Deforestation leads to?","option1":"Climate change","option2":"Better soil","option3":"Clean water","answer":"Climate change","difficulty":"Medium","coins":10},
    {"question":"Which reduces energy consumption?","option1":"LED lights","option2":"Incandescent","option3":"Leaving lights on","answer":"LED lights","difficulty":"Medium","coins":10},
    {"question":"What helps biodiversity?","option1":"Planting native trees","option2":"Introducing invasive species","option3":"Deforestation","answer":"Planting native trees","difficulty":"Medium","coins":10},
    {"question":"Which prevents water pollution?","option1":"Proper waste disposal","option2":"Dumping in rivers","option3":"Burning trash","answer":"Proper waste disposal","difficulty":"Medium","coins":10},
    {"question":"Which reduces air pollution?","option1":"Electric vehicles","option2":"Coal plants","option3":"Burning trash","answer":"Electric vehicles","difficulty":"Medium","coins":10},

    # Hard (15)
    {"question":"Term for gradual rise in Earth's temp due to humans?","option1":"Global Warming","option2":"Climate Change","option3":"Greenhouse Effect","answer":"Global Warming","difficulty":"Hard","coins":15},
    {"question":"Which gas has highest global warming potential?","option1":"Methane","option2":"CO2","option3":"Nitrous Oxide","answer":"Methane","difficulty":"Hard","coins":15},
    {"question":"Which international agreement limits CO2 emissions?","option1":"Paris Agreement","option2":"Kyoto Protocol","option3":"Montreal Protocol","answer":"Paris Agreement","difficulty":"Hard","coins":15},
    {"question":"Term for using resources faster than replenishment?","option1":"Overconsumption","option2":"Recycling","option3":"Sustainability","answer":"Overconsumption","difficulty":"Hard","coins":15},
    {"question":"Largest source of ocean plastic pollution?","option1":"Land-based waste","option2":"Ships","option3":"Natural erosion","answer":"Land-based waste","difficulty":"Hard","coins":15},
    {"question":"Which practice helps carbon sequestration?","option1":"Afforestation","option2":"Deforestation","option3":"Slash & burn","answer":"Afforestation","difficulty":"Hard","coins":15},
    {"question":"Which is a clean energy storage method?","option1":"Batteries","option2":"Coal","option3":"Oil","answer":"Batteries","difficulty":"Hard","coins":15},
    {"question":"Which helps mitigate climate change?","option1":"Reduce fossil fuel use","option2":"Increase coal use","option3":"Deforestation","answer":"Reduce fossil fuel use","difficulty":"Hard","coins":15},
    {"question":"Which sustainable practice reduces soil erosion?","option1":"Terracing","option2":"Clear-cutting","option3":"Overgrazing","answer":"Terracing","difficulty":"Hard","coins":15},
    {"question":"Which energy source has lowest CO2 emissions?","option1":"Solar","option2":"Coal","option3":"Oil","answer":"Solar","difficulty":"Hard","coins":15},
    {"question":"Which contributes to desertification?","option1":"Overgrazing","option2":"Planting trees","option3":"Rainwater harvesting","answer":"Overgrazing","difficulty":"Hard","coins":15},
    {"question":"Which is a carbon-neutral fuel?","option1":"Bioethanol","option2":"Coal","option3":"Oil","answer":"Bioethanol","difficulty":"Hard","coins":15},
    {"question":"Which helps oceans absorb CO2?","option1":"Mangrove restoration","option2":"Deforestation","option3":"Pollution","answer":"Mangrove restoration","difficulty":"Hard","coins":15},
    {"question":"Which sustainable building material absorbs CO2?","option1":"Bamboo","option2":"Concrete","option3":"Plastic","answer":"Bamboo","difficulty":"Hard","coins":15},
    {"question":"Which tech reduces industrial CO2?","option1":"Carbon capture","option2":"Coal burning","option3":"Deforestation","answer":"Carbon capture","difficulty":"Hard","coins":15}
]
with app.app_context():
    # Create tables if they don't exist
    db.create_all()

    # Optional: clear existing questions to avoid duplicates
    # Comment this line if you want to keep old questions
    # Question.query.delete()
    # db.session.commit()

    added_count = 0
    for q in questions:
        # Check if question already exists
        existing = Question.query.filter_by(question=q["question"]).first()
        if not existing:
            question = Question(**q)
            db.session.add(question)
            added_count += 1

    db.session.commit()
    print(f"Database populated successfully! {added_count} new questions added.")